#!/usr/bin/env python3
"""Gap hunt idea 2: daily high / low temperature, bet on what the thermometer has all but settled. PAPER RESEARCH ONLY.

Remote (GitHub Actions, probe gap_temp_<what>):  obs [start end] | peek | trades <file> ...
Files live in bt_cache/gap_temp/ (release gap-store).
"""
import datetime as dt
import gzip
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = "bt_cache/gap_temp"
IEM = "https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py"
US = ("KAUS KMDW KDEN KLAX KMIA KNYC KPHL KATL KBOS KDFW KDCA KEWR KHOU KLAS KMSP KMSY KOKC KPHX KSAN KSAT KSDF KSEA "
      "KSFO KTTN KLGA KDAL KORD").split()
INTL = ("EGLC LFPB RKSI LTAC EDDM LLBG RJTT ZSPD LIMC LEMD EPWA ZUCK ZBAA ZHHH ZUUU ZGSZ UUWW LTFM RKPK EHAM EFHK OEJN "
        "ZGGG ZSQD VILK WSSS WMKK FACT OPKC RPLL SBGR SAEZ CYYZ MMMX MPMG RCSS NZWN LFPG ZSJN").split()


def save(name, obj):
    os.makedirs(D, exist_ok=True)
    p = f"{D}/{name}.json.gz"
    with gzip.open(p + ".tmp", "wt") as f:
        json.dump(obj, f)
    os.replace(p + ".tmp", p)


def load(name, default=None):
    p = f"{D}/{name}.json.gz"
    if not os.path.exists(p):
        return default
    with gzip.open(p, "rt") as f:
        return json.load(f)


def text(url, q):
    url += "?" + urllib.parse.urlencode(q, doseq=True)
    for i in range(5):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 research script"})
            with urllib.request.urlopen(r, timeout=180) as f:
                return f.read().decode("utf-8", "replace")
        except Exception as e:
            print("  retry", i, type(e).__name__, str(e)[:120])
            time.sleep(10 * (i + 1))
    return None


def iem(st, a, b, kinds, cols):
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    q = {"station": st[1:] if st in US else st, "data": cols, "year1": a.year, "month1": a.month, "day1": a.day,
         "year2": b.year, "month2": b.month, "day2": b.day, "tz": "Etc/UTC", "format": "onlycomma", "latlon": "no",
         "elev": "no", "missing": "M", "trace": "T", "direct": "no", "report_type": kinds}
    t = text(IEM, q)
    out = []
    for ln in (t or "").splitlines()[1:]:
        p = ln.split(",", 2)
        if len(p) < 3:
            continue
        ts = int(dt.datetime.strptime(p[1], "%Y-%m-%d %H:%M").replace(tzinfo=dt.timezone.utc).timestamp())
        out.append([ts, p[2]])
    return out


def obs(a="2025-12-27", b="2026-09-15"):
    """METAR (routine + special, raw text) for every station, and 5-minute readings for the US ones."""
    for st in US + INTL:
        n = f"obs_{st}_{a}"
        if load(n):
            continue
        r = {"m": iem(st, a, b, [3], "metar"), "s": iem(st, a, b, [4], "metar")}
        time.sleep(2)
        r["f"] = iem(st, a, b, [1], "tmpf") if st in US else []
        print(st, {k: len(v) for k, v in r.items()}, [v[0] for v in r.values() if v][:3], flush=True)
        save(n, r)
        time.sleep(2)

# ---------- Kalshi tapes
SEAL = "2026-09-15"          # events from this day on are sealed


def wx():
    """The older weather dig's module and cache (markets, results, hourly quotes)."""
    if not os.path.exists("wx_cache/kalshi_markets.json.gz"):
        env = {k: v for k, v in os.environ.items() if k != "STORE_TAG"}
        subprocess.run([sys.executable, "store.py", "pull", "wx_cache"], env=env, check=True, stdout=subprocess.DEVNULL)
    import wxcast
    return wxcast


def kfirst_hour(kind):
    return 9 if kind == "high" else 3


def klist(first="2025-12-28", last=SEAL):
    """Every market whose likely side was bid 85-98.5c at some hourly look late in the day: (market, S, kind, station)."""
    w = wx()
    kst, st, cd = w.load("kalshi_stations"), w.load("stations"), w.load("kalshi_candles")
    out = []
    for s, v in w.load("kalshi_markets").items():
        if s not in kst:
            continue
        kind = "low" if "LOW" in s else "high"
        for m in v:
            d = w.kday(m["e"])
            if not first <= d < last:
                continue
            S = w.lst_day_start(d, st[kst[s]]["tz"])
            h0 = kfirst_hour(kind) + 1
            if any(a and b is not None and (t - S) / 3600 >= h0 and (.85 <= b <= .985 or .85 <= 1 - a <= .985)
                   for t, b, a, _ in cd.get(m["t"]) or []):
                out.append((m, S, kind, kst[s], d))
    return out


def tape(m, t0, t1):
    """1-minute best bid / ask (changes only) and every trade between t0 and t1."""
    import khouse
    import yesno
    w = wx()
    q, last = [], None
    ok = False
    for path in (f"/historical/markets/{m['t']}/candlesticks", f"/series/{m['s']}/markets/{m['t']}/candlesticks"):
        try:
            r = yesno.kget(path, {"start_ts": int(t0), "end_ts": int(t1), "period_interval": 1})
        except Exception:
            continue
        cs = r.get("candlesticks") or []
        if cs:
            ok = True
            for c in cs:
                t, b, a = int(c.get("end_period_ts") or 0), w.kpx(c.get("yes_bid"), "close"), w.kpx(c.get("yes_ask"), "close")
                if (b, a) != last:
                    q.append([t, b, a])
                    last = (b, a)
            break
    tr, done = [], False
    for path in ("/historical/trades", "/markets/trades"):
        tr, cur, done = [], None, False
        try:
            for _ in range(60):
                p = {"ticker": m["t"], "min_ts": int(t0), "max_ts": int(t1) + 1, "limit": 1000}
                if cur:
                    p["cursor"] = cur
                r = yesno.kget(path, p)
                got = r.get("trades") or []
                tr += [x for x in map(khouse.trade_row, got) if x]
                cur = r.get("cursor")
                if not cur or not got:
                    done = True
                    break
        except Exception:
            continue
        if tr:
            break
    tr.sort()
    return {"q": q, "tr": tr, "ok": ok, "done": done}


def ktapes(part="0", of="3", minutes="55"):
    """Tapes of picking-days markets; days are dealt out in `of` parts."""
    part, of = int(part), int(of)
    T0 = time.time()
    todo = [x for x in klist() if dt.date.fromisoformat(x[4]).toordinal() % of == part]
    days = sorted({x[4] for x in todo})
    print(len(todo), "markets", len(days), "days")
    have = set(tapes(keys=True))
    todo = [x for x in todo if x[0]["t"] not in have]
    todo.sort(key=lambda x: x[4])
    box, first, miss = {}, None, 0
    for i in range(0, len(todo), 80):                     # few big files: the release holds 1,000 files for everybody
        js = todo[i:i + 80]
        first = first or js[0][4]
        with ThreadPoolExecutor(8) as ex:
            rs = list(ex.map(lambda x: tape(x[0], x[1] + kfirst_hour(x[2]) * 3600, min(x[0]["close"], x[1] + 32 * 3600)), js))
        miss += sum(not r["ok"] or not r["tr"] for r in rs)
        box.update({x[0]["t"]: r for x, r in zip(js, rs) if r["ok"] and r["done"]})
        out = time.time() - T0 > float(minutes) * 60
        if len(box) >= 1500 or out or i + 80 >= len(todo):
            save(f"kt_{first}_{js[-1][4]}_{part}of{of}", box)
            print(first, js[-1][4], len(box), "markets,", sum(len(r["tr"]) for r in box.values()), "trades", f"{time.time() - T0:.0f}s", flush=True)
            box, first = {}, None
        if out:
            print("time used,", len(todo) - i - 80, "left")
            break
    print("empty in all", miss)


def tapes(keys=False):
    """All tapes saved so far."""
    out = {}
    for f in sorted(os.listdir(D)) if os.path.isdir(D) else []:
        if f.startswith("kt_"):
            for k, v in load(f[:-8]).items():
                out[k] = 1 if keys else v
    return out


# ---------- sealed days (15 Sep - 22 Dec 2026), fetched only after backtest/gaps/temp_rule.md was pushed
def sobs():
    obs("2026-09-13", "2026-12-24")


def slist():
    """Settled markets of the sealed days + each series' fee type."""
    import yesno
    w = wx()
    w.FIRST_DAY, w.HOLDOUT_DAY = SEAL, "2026-12-23"
    out, fee = {}, {}
    for s in w.load("kalshi_stations"):
        try:
            x = yesno.kget(f"/series/{s}", {}).get("series") or {}
            fee[s] = [x.get("fee_type"), x.get("fee_multiplier")]
        except Exception as e:
            fee[s] = str(e)[:80]
        out[s] = w.kalshi_markets(s)
        ds = [w.kday(m["e"]) for m in out[s]]
        print(s, fee[s], len(out[s]), min(ds or ["-"]), max(ds or ["-"]), flush=True)
    save("skm", {"m": out, "fee": fee})


def stapes(part="0", of="2", minutes="100"):
    """Sealed days: hourly quotes first, then tapes of every market with a side bid 85-98.5c at an hourly look late in the day."""
    part, of, T0 = int(part), int(of), time.time()
    w = wx()
    kst, st = w.load("kalshi_stations"), w.load("stations")
    ms = [(m, w.kday(m["e"])) for v in load("skm")["m"].values() for m in v]
    days = sorted({d for _, d in ms})
    have = set(k for f in os.listdir(D) if f.startswith("sk_") for k in load(f[:-8]))
    for d in [x for x in days if dt.date.fromisoformat(x).toordinal() % of == part]:
        today = [m for m, x in ms if x == d and m["t"] not in have]
        if not today:
            continue
        if time.time() - T0 > float(minutes) * 60:
            print("time used before", d)
            break
        with ThreadPoolExecutor(8) as ex:
            cd = dict(ex.map(w.kcandles_one, today))
        todo = []
        for m in today:
            kind = "low" if "LOW" in m["s"] else "high"
            S = w.lst_day_start(d, st[kst[m["s"]]]["tz"])
            if any(a and b is not None and (t - S) / 3600 >= kfirst_hour(kind) + 1 and (.85 <= b <= .985 or .85 <= 1 - a <= .985) for t, b, a, _ in cd[m["t"]]):
                todo.append((m, S + kfirst_hour(kind) * 3600, min(m["close"], S + 32 * 3600)))
        with ThreadPoolExecutor(8) as ex:
            rs = list(ex.map(lambda x: tape(*x), todo))
        box = {x[0]["t"]: r for x, r in zip(todo, rs) if r["ok"] and r["done"]}
        print(d, len(today), "markets, no hourly quotes", sum(not v for v in cd.values()), "| taped", len(todo), "ok", len(box), "no trades", sum(not r["tr"] for r in rs),
              f"{time.time() - T0:.0f}s", flush=True)
        save(f"sk_{d}", box)


def rain():
    """What daily rain markets exist on Kalshi: series, rules, days, and late-day quotes 85-98.5c (picking days only)."""
    import yesno
    w = wx()
    w.HOLDOUT_DAY = SEAL
    ser = [x for x in yesno.kget("/series", {"category": "Climate and Weather"}).get("series") or [] if "RAIN" in x["ticker"] or "SNOW" in x["ticker"]]
    print(len(ser), [(x["ticker"], x.get("frequency"), x.get("fee_type")) for x in ser])
    box = {}
    for x in ser:
        if x.get("frequency") != "daily":
            continue
        ms = w.kalshi_markets(x["ticker"])
        if not ms:
            continue
        with ThreadPoolExecutor(6) as ex:
            cd = dict(ex.map(w.kcandles_one, ms[:400]))
        box[x["ticker"]] = {"m": ms, "c": cd}
        print(x["ticker"], len(ms), "markets", sum(m["vol"] for m in ms) / len(ms), "contracts each |", ms[0]["rules"][:300], flush=True)
    save("rain", box)


def own_push():
    """gap-store was full on 24 Dec (950 files): the last fetches go to this dig's own release, tag gap-temp-store."""
    subprocess.run([sys.executable, "store.py", "push", D], env=dict(os.environ, STORE_TAG="gap-temp-store"), check=False)


def only(prefix):
    """Leave only this run's new files in the folder, so the own release doesn't copy the shared one."""
    for f in os.listdir(D):
        if not f.startswith(prefix):
            os.remove(f"{D}/{f}")


def rsealed():
    rtapes("sealed")
    only("rt_sealed")
    own_push()


def ssealed(part="1", of="2", minutes="170"):
    stapes(part, of, minutes)
    box = {f[3:13]: load(f[:-8]) for f in sorted(os.listdir(D)) if f.startswith("sk_") and dt.date.fromisoformat(f[3:13]).toordinal() % int(of) == int(part)}
    save(f"sd_{part}of{of}", box)
    only("sd_")
    own_push()


def rtapes(which="pick"):
    """KXRAIN (22 cities, closes at local standard midnight whatever happens): 1-minute quotes and trades of the last 20 hours, every market."""
    w = wx()
    if which == "pick":
        ms = load("rain")["KXRAIN"]["m"]
    else:
        w.FIRST_DAY, w.HOLDOUT_DAY = SEAL, "2026-12-23"
        ms = w.kalshi_markets("KXRAIN")
    print(len(ms), "markets")
    with ThreadPoolExecutor(8) as ex:
        rs = list(ex.map(lambda m: tape(m, m["close"] - 20 * 3600, m["close"]), ms))
    print("no quotes", sum(not r["ok"] for r in rs), "cut", sum(not r["done"] for r in rs), "no trades", sum(not r["tr"] for r in rs))
    save("rt_" + which, {m["t"]: dict(r, m=m) for m, r in zip(ms, rs)})


# ---------- Polymarket
def pevents(pages="2000"):
    """Every closed Polymarket daily temperature event, with condition ids. Sealed days go to their own file."""
    import bot
    w = wx()
    st = w.load("stations")
    out, cur, drop, shown = {}, None, Counter(), Counter()
    for _ in range(int(pages)):
        q = {"tag_slug": "daily-temperature", "closed": "true", "limit": 50}
        if cur:
            q["after_cursor"] = cur
        try:
            res = bot.http_json(w.G + "/events/keyset", q)
        except Exception as e:
            print("keyset failed", e)
            break
        evs = bot.envelope_rows(res, "events", "data")
        for e in evs:
            info = bot.wx_event_info(e)
            if info:
                kind, icao, a, b = info
                day, s0, e0, src = (a + dt.timedelta(hours=12)).date().isoformat(), int(a.timestamp()), int(b.timestamp()), "metar"
            else:
                old = w.wunder_info(e)
                if not old:
                    drop["no station"] += 1
                    mon = str(e.get("endDate"))[:7]
                    shown[mon] += 1
                    if shown[mon] <= 2:
                        m0 = (e.get("markets") or [{}])[0]
                        print("no station:", e.get("title"), e.get("endDate"), str(e.get("resolutionSource") or m0.get("resolutionSource"))[:160],
                              "|", str(m0.get("description") or e.get("description"))[:1500].replace("\n", " "))
                    continue
                kind, icao, day = old
                s0 = e0 = None
                src = "wunderground"
            ms = []
            for m in e.get("markets") or []:
                lab = m.get("groupItemTitle") or ""
                b = bot.wx_bucket(lab)
                fin = [bot.fnum(x, None) for x in bot.jlist(m.get("outcomePrices"))]
                toks = bot.market_tokens(m)
                if not b or len(fin) != 2 or len(toks) != 2:
                    continue
                ms.append({"cid": m.get("conditionId"), "lab": lab, "tok": toks, "y": fin[0], "fee": bot.fee_rate(m),
                           "tick": m.get("orderPriceMinTickSize"), "min": m.get("orderMinSize"), "closed": m.get("closedTime"), "rw": m.get("rewardsMinSize")})
            z = (st.get(icao) or {}).get("tz")
            out[str(e.get("id"))] = {"kind": kind, "st": icao, "day": day, "s": s0, "e": e0, "src": src, "tz": z, "title": e.get("title"), "ms": ms}
        cur = res.get("next_cursor") if isinstance(res, dict) else None
        if not cur or not evs:
            break
    print(len(out), "events", dict(drop), sorted(Counter(x["day"][:7] for x in out.values()).items()), Counter(x["src"] for x in out.values()))
    print("no time zone:", Counter(x["st"] for x in out.values() if not x["tz"]))
    save("pev_pick", {k: v for k, v in out.items() if v["day"] < SEAL})
    save("pev_sealed", {k: v for k, v in out.items() if v["day"] >= SEAL})


def hf(st="KMDW"):
    """Does the 5-minute feed carry temperatures?"""
    for d in (("2026-06-01", "2026-06-02"),):
        for r in iem(st, d[0], d[1], [1], "metar")[100:106] + iem(st, d[0], d[1], [1], "tmpf,metar")[100:103]:
            print(r)
    t = text("https://mesonet.agron.iastate.edu/cgi-bin/request/asos1min.py", {"station": st[1:], "vars": "tmpf", "sts": "2026-06-01T12:00Z",
             "ets": "2026-06-01T13:00Z", "sample": "1min", "what": "view", "tz": "UTC", "delim": "comma"})
    print((t or "")[:800])


def ptapes(which="pick", mod="9", rest="4", first="2026-04-01", minutes="100"):
    """Every real trade late in the local day for a sample of Polymarket city-days (one day in `mod`)."""
    import bot
    import informed
    from zoneinfo import ZoneInfo
    T0 = time.time()
    ev = [e for e in load(f"pev_{which}").values() if e["tz"] and e["day"] >= first and dt.date.fromisoformat(e["day"]).toordinal() % int(mod) == int(rest)]
    for d in sorted({e["day"] for e in ev}):
        n = f"pt_{d}"
        if load(n) is not None:
            continue
        if time.time() - T0 > float(minutes) * 60:
            print("time used before", d)
            break
        js = []
        for e in ev:
            if e["day"] == d:
                z = dt.datetime.fromisoformat(d).replace(tzinfo=ZoneInfo(e["tz"]))
                js += [(m["cid"], m["tok"], int((z + dt.timedelta(hours=9 if e["kind"] == "high" else 3)).timestamp())) for m in e["ms"]]

        def one(j):
            for i in range(3):
                try:
                    rows, more = informed.tape(j[0], 60)
                    break
                except Exception as x:
                    err = x
                    time.sleep(5)
            else:
                return j[0], None
            tt = []
            for r in rows:
                t = bot.fnum(bot.pick(r, "timestamp", "time"))
                t = int(t / 1000 if t > 1e11 else t)
                oi, px, sh = r.get("outcome_index"), bot.fnum(r.get("price")), bot.fnum(r.get("size"))
                if oi not in (0, 1):
                    tok = str(bot.pick(r, "token_id", "asset", default=""))
                    oi = 0 if tok == j[1][0] else 1 if tok == j[1][1] else None
                if t and oi is not None and 0 < px < 1 and sh > 0:
                    tt.append([t, oi, str(r.get("side") or "").upper()[:1], px, round(sh, 1)])
            tt.sort()
            k = sum(x[0] < j[2] for x in tt)
            return j[0], {"n": len(tt), "more": more, "tr": tt[max(0, k - 5):]}
        with ThreadPoolExecutor(8) as ex:
            box = dict(ex.map(one, js))
        print(d, len(js), "markets, failed", sum(v is None for v in box.values()), "empty", sum(v is not None and not v["n"] for v in box.values()), "cut", sum(bool(v and v["more"]) for v in box.values()),
              "trades kept", sum(len(v["tr"]) for v in box.values() if v), f"{time.time() - T0:.0f}s", flush=True)
        save(n, box)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
