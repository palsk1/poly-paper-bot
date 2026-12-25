#!/usr/bin/env python3
"""Read-only check: do our Polymarket lookups still see every market since Protocol V2 started (1 Dec 2026)?
Asks each listing the bot uses with and without version=v1&v2, compares what comes back, and tries books, price history and
trades on a few V2 markets. Changes nothing, saves nothing.   python3 polyv2.py   (probe nfx_polyv2)
`history` = only the price-history address behind quiet_no and the older digs (probe nfx_polyv2_history)"""
import collections
import datetime as dt
import json
import re
import sys
import time

import bot
from bot import CLOB, DATA, GAMMA, envelope_rows, http_json

BOTH = ("version", ["v1", "v2"])
now = dt.datetime.now(dt.timezone.utc)
iso = lambda h: (now + dt.timedelta(hours=h)).strftime("%Y-%m-%dT%H:%M:%SZ")


def tryget(url, p=None):
    try:
        return http_json(url, p), None
    except Exception as e:
        return None, str(e)[:160]


def pages(path, params, key, n=12):
    out, cur = [], None
    for _ in range(n):
        res, err = tryget(f"{GAMMA}/{path}/keyset", {**params, **({"after_cursor": cur} if cur else {})})
        if err:
            print("   error", err)
            break
        rows = envelope_rows(res, key, "data")
        out += rows
        cur = res.get("next_cursor") if isinstance(res, dict) else None
        if not rows or not cur:
            break
    return out


def ver(m):
    return str(m.get("version"))


def compare(name, path, params, key):
    """The same listing as the bot asks it, then asking for v1 and v2."""
    a, b = pages(path, params, key), pages(path, {**params, BOTH[0]: BOTH[1]}, key)
    ms = lambda rows: [m for e in rows for m in (e.get("markets") or [])] if key == "events" else rows
    ia, ib = {str(x.get("id")) for x in a}, {str(x.get("id")) for x in b}
    miss = [x for x in b if str(x.get("id")) not in ia]
    print(f"\n{name}: as the bot asks {len(a)} {key} {dict(collections.Counter(map(ver, ms(a))))} | asking both {len(b)} "
          f"{dict(collections.Counter(map(ver, ms(b))))} | only seen when asking both: {len(ib - ia)}")
    for x in miss[:6]:
        print("   missed:", x.get("slug"), "| created", str(x.get("createdAt"))[:16], "| 24h $", x.get("volume24hr"), "| end", x.get("endDate"))
    return b


def one(label, m):
    toks = bot.market_tokens(m)
    print(f"\n{label}: {m.get('slug')} version {ver(m)} conditionId {m.get('conditionId')} (len {len(str(m.get('conditionId')))}) "
          f"clobTokenIds {str(m.get('clobTokenIds'))[:60]} positionIds {str(m.get('positionIds'))[:60]} fee {bot.fee_rate(m)} {m.get('feeSchedule')}")
    if not toks:
        print("   NO TOKENS read by bot.market_tokens; keys:", sorted(m)[:90])
        return
    b, e = tryget(f"{CLOB}/book", {"token_id": toks[0]})
    print("   book:", e or {k: (len(v) if isinstance(v, list) else str(v)[:30]) for k, v in b.items()})
    for nm, u, p in (("history", f"{DATA}/v2/prices-history", {"token_id": toks[0], "interval": "1w"}),
                     ("trades", f"{DATA}/v2/trades", {"condition_id": m.get("conditionId"), "limit": 5})):
        r, e = tryget(u, p)
        rows = [] if e else envelope_rows(r, "data", "history", "trades")
        print(f"   {nm}:", e or f"{len(rows)} rows, last {json.dumps(rows[-1:])[:260]}")
    r = bot.market_by_slug(m.get("slug"))
    print("   by slug:", "found" if r else "NOT FOUND", ver(r or {}), "tokens", len(bot.market_tokens(r)))


def main():
    sp = compare("sports games, next 60 h (soccer_draw, sharp_pinnacle)", "events",
                 {"tag_id": 100639, "closed": "false", "limit": 50, "end_date_min": iso(0), "end_date_max": iso(60)}, "events")
    st = compare("stock prices (stock_no)", "events", {"tag_id": 604, "closed": "false", "limit": 50}, "events")
    compare("mentions (mention_no, word_no)", "events", {"tag_id": 100343, "closed": "false", "limit": 50}, "events")
    cr = compare("crypto prices", "events", {"tag_slug": "crypto-prices", "closed": "false", "limit": 50}, "events")
    compare("daily temperature", "events", {"tag_slug": "daily-temperature", "closed": "false", "limit": 50}, "events")
    al = compare("all markets ending within 3 h", "markets", {"closed": "false", "limit": 100, "end_date_min": iso(0), "end_date_max": iso(3)}, "markets")
    # the recorder's plain list
    for q in ({}, {BOTH[0]: BOTH[1]}):
        r, e = tryget(f"{GAMMA}/markets", {"closed": "false", "active": "true", "limit": 100, "offset": 0, "order": "volume24hr",
                                           "ascending": "false", "end_date_min": iso(0), "end_date_max": iso(3), **q})
        rows = envelope_rows(r, "markets", "data") if not e else []
        print(f"\nrecorder list {'asking both' if q else 'as asked'}:", e or f"{len(rows)} {dict(collections.Counter(map(ver, rows)))}")
    print("\n--- soccer draws by version, asking both, by hours to start")
    c = collections.Counter()
    for e in sp:
        for m in e.get("markets") or []:
            if "end in a draw" in str(m.get("question", "")).lower() or str(m.get("groupItemTitle") or "").lower().startswith("draw"):
                s = bot.parse_iso(str(m.get("gameStartTime") or e.get("startTime") or "").replace(" ", "T").replace("+00", "Z"))
                h = (s - now).total_seconds() / 3600 if s else -1
                c[(ver(m), "20-28h" if 20 <= h <= 28 else "other")] += 1
    print(dict(c))
    print("\n--- slugs the bot builds itself")
    t = int(time.time())
    ev = [f"{s}-updown-{k}-{t - t % n}" for s in ("btc", "eth", "sol") for k, n in (("5m", 300), ("15m", 900), ("1h", 3600))]
    for s in ev:
        rows, e = tryget(f"{GAMMA}/markets?slug={s}")
        r2, e2 = tryget(f"{GAMMA}/markets/slug/{s}")
        x, e3 = tryget(f"{GAMMA}/events", {"slug": s})
        print(s, "| ?slug=", e or [(ver(m), len(bot.market_tokens(m)), bot.fee_rate(m)) for m in rows], "| /slug/", e2 or ver(r2),
              "| events", e3 or [[ver(m) for m in (v.get("markets") or [])] for v in x])
    seen = collections.Counter()
    for lab, evs in (("sports", sp), ("stock", st), ("crypto", cr), ("soon", [{"markets": al}])):
        for e in evs:
            for m in e.get("markets") or []:
                if ver(m) == "v2" and seen[lab] < 2 and m.get("acceptingOrders") is not False:
                    seen[lab] += 1
                    one(lab, m)
    print("\nfee rates now, by first tag / type:", collections.Counter((m.get("feeType"), bot.fee_rate(m), ver(m)) for m in al).most_common(20))


def history():
    """Does the price history behind quiet_no and the older digs work on the v2 address? Runs the real quiet_no scan."""
    import backtest as bt
    real, got = bot.week_range, []
    bot.week_range = lambda tok: (got.append(real(tok)), got[-1])[1]      # note every answer the scan gets
    names = [n for n, t in bot.CFG["tracks"].items() if t.get("source") == "quiet"]
    for n, cands in bot.quiet_candidates(names).items():
        for c in cands[:15]:
            print(f"  {n}: {json.dumps(c, default=str)[:260]}")
    bot.week_range = real
    print(f"  {len(got)} markets asked, {sum(x is None for x in got)} without history; moved this week (cents, points):",
          sorted((round(100 * x[0], 1), x[1]) for x in got if x))
    ms = pages("markets", {"closed": "false", "order": "volume24hr", "ascending": "false", "limit": 50}, "markets", 1)[:4]
    t1 = int(time.time())
    for m in ms:
        tok = bot.market_tokens(m)[0]
        print(str(m.get("question"))[:60], "| week_range", bot.week_range(tok))
        for bucket, span in ((60, 3 * 3600), (300, 2 * 86400), (3600, 30 * 86400)):
            pts = bt.v2_window(tok, t1 - span, t1, bucket)
            gaps = sorted(b[0] - a[0] for a, b in zip(sorted(pts), sorted(pts)[1:]))
            print(f"   one point per {bucket} s, {span // 3600} h back: {len(pts)} points, middle gap {gaps[len(gaps) // 2] if gaps else None} s")


if __name__ == "__main__":
    history() if "history" in sys.argv else main()
