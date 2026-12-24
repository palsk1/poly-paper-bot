#!/usr/bin/env python3
"""shape probe"""
import json, sys, time
import bot
def g(u, p):
    try:
        r = bot.http_json(u, p, retries=1)
        return r
    except Exception as e:
        return {"ERR": str(e)[:300]}
def shapes():
    a = "0xa2cced8bfae7d645f7f437fb76becf2fcbb70cbc"
    act = g(f"{bot.DATA}/v2/activity", {"user": a, "limit": 500})
    rows = bot.envelope_rows(act, "data")
    print("ACT", len(rows), json.dumps(rows[:2])[:2500]); print({k: v for k, v in act.items() if k != "data"} if isinstance(act, dict) else "")
    tr = bot.envelope_rows(g(f"{bot.DATA}/v2/trades", {"user": a, "limit": 500}), "data")
    print("TR", len(tr), json.dumps(tr[:1])[:1500])
    print("spans", [(min(r["timestamp"] for r in x), max(r["timestamp"] for r in x)) for x in (rows, tr) if x])
    for st in ("OPEN", "CLOSED"):
        po = bot.envelope_rows(g(f"{bot.DATA}/v2/positions", {"user": a, "limit": 500, "status": st}), "data", "positions")
        print("POS", st, len(po), json.dumps(po[:1])[:1800])
    b = next(r for r in rows if r.get("type") == "TRADE")
    slug, cid, t = b.get("slug"), b.get("condition_id"), int(b["timestamp"])
    m = bot.envelope_rows(g(f"{bot.GAMMA}/markets", {"slug": slug}), "markets", "data") or bot.envelope_rows(g(f"{bot.GAMMA}/markets", {"slug": slug, "closed": "true"}), "markets", "data")
    print("GAMMA", json.dumps(m[:1])[:5000])
    for extra in ({}, {"start": t, "end": t + 600}, {"start_time": t, "end_time": t + 600}, {"startTs": t, "endTs": t + 600}, {"after": t, "before": t + 600}, {"from": t, "to": t + 600}, {"start_ts": t, "end_ts": t + 600}, {"min_timestamp": t, "max_timestamp": t + 600}):
        r = g(f"{bot.DATA}/v2/trades", dict({"condition_id": cid, "limit": 500}, **extra))
        x = bot.envelope_rows(r, "data")
        print("TAPE", extra, len(x), (min(q["timestamp"] for q in x) - t, max(q["timestamp"] for q in x) - t) if x else str(r)[:200])
    for extra in ({"start": t - 86400, "end": t}, {"sortDirection": "ASC"}):
        x = bot.envelope_rows(g(f"{bot.DATA}/v2/activity", dict({"user": a, "limit": 500}, **extra)), "data")
        print("ACT", extra, len(x), (min(q["timestamp"] for q in x) - t, max(q["timestamp"] for q in x) - t) if x else 0)
    if m:
        tok = json.loads(m[0]["clobTokenIds"])[0]
        for extra in ({"startTs": t - 3600, "endTs": t + 3600, "fidelity": 1}, {"interval": "max", "fidelity": 1}):
            h = (g(f"{bot.CLOB}/prices-history", dict({"market": tok}, **extra)) or {}).get("history") or []
            print("HIST", extra, len(h), h[:3])
if __name__ == "__main__":
    {"shapes": shapes}[sys.argv[1]](*sys.argv[2:])
