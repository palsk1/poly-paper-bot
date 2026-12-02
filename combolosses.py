#!/usr/bin/env python3
"""Combo house: every loss looked at for patterns (Jan, 2 Dec 2026: "review all combo house losses ... look for any
pattern or strategy that would mitigate as many as possible"). Report: backtest/combolosses.md.

Research only. Nothing here changes the listener (quoter/quoter.py) or its locked pass rule (PROTOCOL 5c).

    python3 combolosses.py fetch     # on a runner (probe `cl_fetch`): squeeze the listener's day files (release
                                     # `quoter-data`) to the requests that really sold, and look up every leg's result
                                     # and market slug on Gamma. Saved in the price store, bt_cache/cmbq/. Resumable.
    python3 combolosses.py report    # cuts, rule search on the early days, check on the held-back days
    python3 combolosses.py selftest

Data (bt_cache/cmbq/, `python3 store.py pull bt_cache/cmbq`):
  sold.jsonl.gz   one line per priced request that sold (any pro or us), with the winning trade under "trade",
                  plus the listener's "after" lines (legs read again when the sale was heard) and start notes
  names.json.gz   leg token -> title, outcome, event id, kind, game start
  legres.json.gz  leg token -> {"r": 1 won / 0 lost / None open, "slug": market slug, "ev": event slug,
                  "closed": closedTime, "vol": volume}
"""
import collections
import gzip
import json
import os
import sys
import tempfile
import time
import urllib.request

DIR = "bt_cache/cmbq"
GAMMA = "https://gamma-api.polymarket.com"


def _is_req(ln):
    return '"k": "req"' in ln or '"k":"req"' in ln


def squeeze(paths, out_path):
    """Day files -> one small file of sold requests (+ after lines and start notes); returns (names, count)."""
    names, n = {}, 0
    with gzip.open(out_path, "wt") as out:
        for p in paths:
            tr = {}
            with gzip.open(p, "rt") as f:
                for ln in f:
                    if _is_req(ln):
                        continue
                    try:
                        x = json.loads(ln)
                    except ValueError:
                        continue
                    k = x.get("k")
                    if k == "trade" and x.get("rfq"):
                        tr[x["rfq"]] = x
                    elif k == "legs":
                        names.update(x.get("legs") or {})
                    elif k == "after" or (k == "note" and x.get("what") in ("start", "auth", "disconnected")):
                        out.write(json.dumps(x, separators=(",", ":")) + "\n")
            with gzip.open(p, "rt") as f:
                for ln in f:
                    if not _is_req(ln):
                        continue
                    try:
                        x = json.loads(ln)
                    except ValueError:
                        continue
                    t = tr.get(x.get("rfq"))
                    if t:
                        x["trade"] = {k: t.get(k) for k in ("price", "size", "at", "side", "dir")}
                        out.write(json.dumps(x, separators=(",", ":")) + "\n")
                        n += 1
            print(os.path.basename(p), "trades", len(tr), "sold requests so far", n, flush=True)
    return names, n


def _market_rows(toks, closed):
    import bot
    try:
        ms = bot.http_json(GAMMA + "/markets", {"clob_token_ids": toks, "closed": "true" if closed else "false", "limit": 100})
    except Exception as e:  # noqa: BLE001
        return {"error": str(e)}
    return ms if isinstance(ms, list) else []


def _take(ms, want, got):
    for m in ms:
        try:
            toks = json.loads(m["clobTokenIds"]) if isinstance(m.get("clobTokenIds"), str) else m.get("clobTokenIds") or []
            px = json.loads(m["outcomePrices"]) if isinstance(m.get("outcomePrices"), str) else m.get("outcomePrices") or []
        except (ValueError, KeyError):
            continue
        ev = (m.get("events") or [{}])[0] if isinstance(m.get("events"), list) else {}
        for i, tok in enumerate(toks):
            if tok not in want:
                continue
            r = None
            if m.get("closed") and i < len(px):
                p = float(px[i])
                r = 1 if p >= 0.99 else 0 if p <= 0.01 else None
            got[tok] = {"r": r, "slug": m.get("slug"), "ev": ev.get("slug"), "series": ev.get("seriesSlug"),
                        "closed": m.get("closedTime"), "end": m.get("endDate"), "vol": m.get("volumeNum") or m.get("volume"),
                        "type": m.get("sportsMarketType"), "isclosed": bool(m.get("closed"))}


def resolve(toks, old=None, workers=8, batch=20):
    """Result + slug of every leg token from Gamma. Tries 20 tokens a call; anything missing is asked one by one."""
    from concurrent.futures import ThreadPoolExecutor
    got = dict(old or {})
    todo = [t for t in toks if t not in got or got[t].get("r") is None]
    print("legs to look up", len(todo), "of", len(toks), flush=True)

    def job(chunk):
        loc, want = {}, set(chunk)
        for closed in (True, False):
            ms = _market_rows(chunk, closed)
            if isinstance(ms, dict):
                continue
            _take(ms, want, loc)
        for t in chunk:
            if t not in loc and len(chunk) > 1:
                for closed in (True, False):
                    ms = _market_rows([t], closed)
                    if not isinstance(ms, dict):
                        _take(ms, {t}, loc)
                    if t in loc:
                        break
        return loc
    chunks = [todo[i:i + batch] for i in range(0, len(todo), batch)]
    done = 0
    with ThreadPoolExecutor(workers) as ex:
        for loc in ex.map(job, chunks):
            got.update(loc)
            done += 1
            if done % 100 == 0:
                print("chunks", done, "of", len(chunks), "known", len(got), flush=True)
    return got


def fetch():
    import bot
    os.makedirs(DIR, exist_ok=True)
    rel = bot.http_json("https://api.github.com/repos/palsk1/poly-paper-bot/releases/tags/quoter-data")
    tmp = tempfile.mkdtemp()
    paths = []
    for a in sorted(rel.get("assets") or [], key=lambda a: a["name"]):
        if not a["name"].endswith(".jsonl.gz"):
            continue
        p = os.path.join(tmp, a["name"])
        urllib.request.urlretrieve(a["browser_download_url"], p)
        paths.append(p)
        print("got", a["name"], os.path.getsize(p), flush=True)
    names, n = squeeze(paths, os.path.join(DIR, "sold.jsonl.gz"))
    json.dump(names, gzip.open(os.path.join(DIR, "names.json.gz"), "wt"), separators=(",", ":"))
    toks = set()
    with gzip.open(os.path.join(DIR, "sold.jsonl.gz"), "rt") as f:
        for ln in f:
            x = json.loads(ln)
            if x.get("k") == "req":
                toks |= set(x.get("tokens") or [])
    old = {}
    lp = os.path.join(DIR, "legres.json.gz")
    if os.path.exists(lp):
        old = json.load(gzip.open(lp, "rt"))
    got = resolve(sorted(toks), old)
    json.dump(got, gzip.open(lp, "wt"), separators=(",", ":"))
    c = collections.Counter("won" if v.get("r") == 1 else "lost" if v.get("r") == 0 else "open" for v in got.values())
    print("sold requests", n, "legs", len(toks), "looked up", len(got), dict(c), "not found", len(toks - set(got)))
    for t in list(got)[:3]:
        print(t[:14], got[t])


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    t0 = time.time()
    {"fetch": fetch}[cmd]()
    print(f"done in {time.time() - t0:.0f}s")
