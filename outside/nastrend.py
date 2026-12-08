"""Nasdaq "noise-filtered intraday trend" strategy check (8 Dec 2026, Jan: "check this").

A forum post ("The Strategy I Couldn't Break") claims a 5-minute trend rule on the Nasdaq 100 price bet (CFD)
keeps making money. It borrows the "noise boundary" of Zarattini, Aziz & Barbon, "Beat the Market" (2024).
This file gets the prices and replays both the paper's rule and the post's rule with real buy/sell gaps.

    python3 outside/nastrend.py fetch2 [first_year]  # probe out_nastrend_fetch2_2010: histdata.com 1-minute candles (used for the report)
    python3 outside/nastrend.py fetch [first_year]   # probe out_nastrend_fetch: Dukascopy 1-minute BID and ASK candles (slow)
                                                     #   of the Nasdaq 100 and S&P 500 price bets -> bt_cache/out_nastrend/
    python3 outside/nastrend.py run                  # the tests (needs `store.py pull bt_cache/out_nastrend`); prints the report
    python3 outside/nastrend.py selftest             # offline checks of the indicator code

Rules were written down before the first run: backtest/nastrend_prereg.md. Report: backtest/nastrend.md.
Paper only, research only: nothing here places an order.
"""
import datetime as dt
import lzma
import os
import struct
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np

UTC = dt.timezone.utc
DIR = "bt_cache/out_nastrend"
DUKA = "https://datafeed.dukascopy.com/datafeed/{sym}/{y}/{m:02d}/{d:02d}/{side}_candles_min_1.bi5"
SYMS = {"nas": "USATECHIDXUSD", "spx": "USA500IDXUSD"}
POINT = 1000.0          # Dukascopy index prices come as whole thousandths of an index point


def P(*a):
    print(*a, flush=True)


# ------------------------------------------------------------------ fetch
def duka_day(sym, side, day):
    """One UTC day of 1-minute candles -> array rows (t, open, high, low, close, volume); None = failed, [] = no data."""
    url = DUKA.format(sym=sym, side=side, y=day.year, m=day.month - 1, d=day.day)
    raw = None
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            time.sleep(2 + 4 * i)
        except Exception:
            time.sleep(2 + 4 * i)
    if raw is None:
        return None
    if not raw:
        return []
    try:
        data = lzma.decompress(raw)
    except Exception:
        return None
    t0 = int(dt.datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp())
    out = []
    for j in range(0, len(data) - 23, 24):
        t, o, c, lo, hi, v = struct.unpack(">5if", data[j:j + 24])
        if v > 0:                                   # closed-market minutes come as flat candles with no volume
            out.append((t0 + t, o, hi, lo, c, v))
    return out


def fetch(first_year=2012):
    os.makedirs(DIR, exist_ok=True)
    today = dt.datetime.now(UTC).date()
    for key, sym in SYMS.items():
        for year in range(first_year, today.year + 1):
            for side in ("BID", "ASK"):
                path = f"{DIR}/{key}_{side.lower()}_{year}.npz"
                if os.path.exists(path) and year < today.year:
                    continue
                days = []
                d = dt.date(year, 1, 1)
                while d.year == year and d < today:
                    if d.weekday() != 5:            # no Saturdays
                        days.append(d)
                    d += dt.timedelta(days=1)
                with ThreadPoolExecutor(6) as ex:
                    res = list(ex.map(lambda x: duka_day(sym, side, x), days))
                bad = sum(1 for r in res if r is None)
                rows = [x for r in res if r for x in r]
                if not rows:
                    P(f"{key} {side} {year}: no data ({bad} failed days)")
                    continue
                a = np.array(rows, dtype=np.float64)
                np.savez_compressed(path, t=a[:, 0].astype(np.int64), o=a[:, 1].astype(np.int32), h=a[:, 2].astype(np.int32),
                                    l=a[:, 3].astype(np.int32), c=a[:, 4].astype(np.int32), v=a[:, 5].astype(np.float32))
                P(f"{key} {side} {year}: {len(rows):,} minutes, {sum(1 for r in res if r)} days with data, {bad} failed days, "
                  f"{os.path.getsize(path) / 1e6:.1f} MB")


# ------------------------------------------------------------------ second source: histdata.com (BID only, no volume)
HD = "https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/{pair}/{path}"
HDS = {"nas": "nsxusd", "spx": "spxusd"}


def hd_get(pair, year, month=None):
    """One year (or one month of the running year) of histdata.com 1-minute BID candles -> rows, or None."""
    import io
    import re
    import urllib.parse
    import zipfile
    page = HD.format(pair=pair, path=f"{year}/{month}" if month else str(year))
    ua = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
    try:
        with urllib.request.urlopen(urllib.request.Request(page, headers=ua), timeout=60) as r:
            html = r.read().decode("utf-8", "replace")
        f = dict(re.findall(r'id="(tk|date|datemonth|platform|timeframe|fxpair)" value="([^"]*)"', html))
        if "tk" not in f:
            P("  no form on", page, len(html))
            return None
        body = urllib.parse.urlencode(f).encode()
        req = urllib.request.Request("https://www.histdata.com/get.php", data=body, headers=dict(ua, Referer=page,
                                     **{"Content-Type": "application/x-www-form-urlencoded"}))
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = r.read()
        z = zipfile.ZipFile(io.BytesIO(raw))
        name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
        txt = z.read(name).decode()
    except Exception as e:
        P("  failed", page, str(e)[:120])
        return None
    rows = []
    for ln in txt.splitlines():
        a = ln.split(";")
        if len(a) < 5:
            continue
        s = a[0]
        t = int(dt.datetime(int(s[:4]), int(s[4:6]), int(s[6:8]), int(s[9:11]), int(s[11:13]), tzinfo=UTC).timestamp()) + 5 * 3600
        rows.append((t, float(a[1]), float(a[2]), float(a[3]), float(a[4])))          # file clock = New York winter time, all year
    return rows


def fetch2(first_year=2010):
    os.makedirs(DIR, exist_ok=True)
    now = dt.datetime.now(UTC)
    for key, pair in HDS.items():
        for year in range(int(first_year), now.year + 1):
            path = f"{DIR}/hd_{key}_{year}.npz"
            if os.path.exists(path) and year < now.year:
                continue
            rows = hd_get(pair, year)
            if rows is None and year == now.year:
                rows = []
                for m in range(1, now.month + 1):
                    r = hd_get(pair, year, m)
                    rows += r or []
                    time.sleep(1)
            if not rows:
                P(f"{key} {year}: nothing")
                continue
            a = np.array(rows, dtype=np.float64)
            np.savez_compressed(path, t=a[:, 0].astype(np.int64), o=a[:, 1].astype(np.float32), h=a[:, 2].astype(np.float32),
                                l=a[:, 3].astype(np.float32), c=a[:, 4].astype(np.float32))
            P(f"{key} {year}: {len(rows):,} minutes, first {rows[0]}, {os.path.getsize(path) / 1e6:.1f} MB")
            time.sleep(1)


# ------------------------------------------------------------------ load
GAP = {"nas": 4e-5, "spx": 7e-5}   # buy/sell gap as a share of the price when the source has BID only: a retail broker's
                                   # gap today (Nasdaq 1 point at 25,000, S&P 0.5 at 6,800), the same share in every year.
                                   # load(key, gap=1.0) = a fixed number of points instead; gap=0 = no cost.


def load(key, gap=None):
    """All years of one index as 1-minute arrays: t (unix), loc (New York clock as fake unix seconds), bo/bh/bl/bc (bid),
    ao/ah/al/ac (ask), v. Index points. Uses histdata.com files (hd_*, BID only: ask = bid + gap, no volume) when they
    are there, else Dukascopy's BID and ASK files."""
    import glob
    from zoneinfo import ZoneInfo
    hd = sorted(glob.glob(f"{DIR}/hd_{key}_*.npz"))
    if hd:
        parts = [np.load(f) for f in hd]
        raw = {k: np.concatenate([p[k] for p in parts]).astype(np.float64) for k in ("t", "o", "h", "l", "c")}
        t, i = np.unique(raw["t"].astype(np.int64), return_index=True)
        d = {"t": t, "v": np.ones(len(t))}
        for k in "ohlc":
            d["b" + k] = raw[k][i]
            d["a" + k] = raw[k][i] * (1 + GAP[key]) if gap is None else raw[k][i] + gap
    else:
        side = {}
        for sd in ("bid", "ask"):
            parts = [np.load(f) for f in sorted(glob.glob(f"{DIR}/{key}_{sd}_*.npz"))]
            if not parts:
                raise SystemExit(f"no files for {key} in {DIR}: run `python3 store.py pull {DIR}` first")
            side[sd] = {k: np.concatenate([p[k] for p in parts]) for k in ("t", "o", "h", "l", "c", "v")}
            o = np.argsort(side[sd]["t"], kind="stable")
            side[sd] = {k: a[o] for k, a in side[sd].items()}
        t, ib, ia = np.intersect1d(side["bid"]["t"], side["ask"]["t"], return_indices=True)
        d = {"t": t, "v": side["bid"]["v"][ib].astype(np.float64)}
        for sd, idx, pre in (("bid", ib, "b"), ("ask", ia, "a")):
            for k in "ohlc":
                d[pre + k] = side[sd][k][idx] / POINT
    ny = ZoneInfo("America/New_York")
    days = t // 86400
    ud = np.unique(days)
    off = np.array([dt.datetime.fromtimestamp(int(x) * 86400 + 15 * 3600, ny).utcoffset().total_seconds() for x in ud], dtype=np.int64)
    d["loc"] = t + off[np.searchsorted(ud, days)]
    return d


def bars5(d):
    """5-minute BID candles on the New York clock. end = the candle's closing time (fake unix), last = index of its last minute."""
    b = d["loc"] // 300
    first = np.flatnonzero(np.r_[True, b[1:] != b[:-1]])
    last = np.r_[first[1:] - 1, len(b) - 1]
    return {"end": (b[first] + 1) * 300, "o": d["bo"][first], "h": np.maximum.reduceat(d["bh"], first),
            "l": np.minimum.reduceat(d["bl"], first), "c": d["bc"][last], "last": last}


def ema(x, n):
    a = 2.0 / (n + 1)
    out = np.empty(len(x))
    e = x[0]
    for i, v in enumerate(x):
        e += a * (v - e)
        out[i] = e
    return out


def roll(x, n, fn):
    """fn over the n values ENDING at each place (first n-1 places nan)."""
    from numpy.lib.stride_tricks import sliding_window_view as sw
    out = np.full(len(x), np.nan)
    out[n - 1:] = fn(sw(x, n), axis=1)
    return out


def eff_ratio(c, n=20):
    out = np.full(len(c), np.nan)
    step = np.abs(np.diff(c))
    path = roll(step, n, np.sum)
    out[n:] = np.abs(c[n:] - c[:-n]) / np.where(path[n - 1:] > 0, path[n - 1:], np.nan)
    return out


def atr(b, n=14):
    pc = np.r_[b["c"][0], b["c"][:-1]]
    tr = np.maximum(b["h"], pc) - np.minimum(b["l"], pc)
    return roll(tr, n, np.mean)


def sessions(d, b, look=14):
    """Per trading day: 9:30 open, 16:00 close, and the paper's noise boundary on every 5-minute candle of 9:35-16:00.
    Returns ub, lb (per 5-minute candle, nan outside), tod (minute of the New York day at the candle's close), day."""
    tod = (b["end"] % 86400) // 60
    day = (b["end"] - 1) // 86400
    mtod = (d["loc"] % 86400) // 60
    mday = d["loc"] // 86400
    ub = np.full(len(tod), np.nan)
    lb = np.full(len(tod), np.nan)
    insess = (tod > 570) & (tod <= 960)
    hist = []                      # per finished session: {slot: move}
    prev_close = None
    info = {}
    idx_by_day = {}
    starts = np.flatnonzero(np.r_[True, day[1:] != day[:-1]])
    ends = np.r_[starts[1:], len(day)]
    ms = np.flatnonzero(np.r_[True, mday[1:] != mday[:-1]])
    me = np.r_[ms[1:], len(mday)]
    mrange = {int(mday[s]): (s, e) for s, e in zip(ms, me)}
    for s, e in zip(starts, ends):
        dy = int(day[s])
        if dy not in mrange:
            continue
        m0, m1 = mrange[dy]
        mt = mtod[m0:m1]
        k = np.searchsorted(mt, 570)
        cash = int(((mt >= 570) & (mt < 960)).sum())
        if k >= len(mt) or mt[k] > 574 or cash < 300 or dt.date.fromordinal(719163 + dy).weekday() > 4:
            continue
        op = d["bo"][m0 + k]
        k2 = np.searchsorted(mt, 960) - 1
        cl = d["bc"][m0 + k2]
        ii = np.arange(s, e)[insess[s:e]]
        slots = tod[ii]
        mv = np.abs(b["c"][ii] / op - 1)
        if len(hist) >= look and prev_close is not None:
            sig = np.full(len(ii), np.nan)
            for j, sl in enumerate(slots):
                vals = [h[sl] for h in hist[-look:] if sl in h]
                if len(vals) == look:
                    sig[j] = sum(vals) / look
            ub[ii] = max(op, prev_close) * (1 + sig)
            lb[ii] = min(op, prev_close) * (1 - sig)
        hist.append(dict(zip(slots.tolist(), mv.tolist())))
        info[dy] = (op, cl, m0, m1)
        prev_close = cl
    return ub, lb, tod, day, info


# ------------------------------------------------------------------ the post's rule
def prep(key, gap=None):
    d = load(key, gap)
    b = bars5(d)
    ub, lb, tod, day, info = sessions(d, b)
    c = b["c"]
    e = ema(c, 16)
    e3 = np.r_[[np.nan] * 3, e[:-3]]
    hi8 = np.r_[np.nan, roll(b["h"], 8, np.max)[:-1]]
    lo8 = np.r_[np.nan, roll(b["l"], 8, np.min)[:-1]]
    er = eff_ratio(c, 20)
    a = atr(b, 14)
    mtod = (d["loc"] % 86400) // 60
    mday = d["loc"] // 86400
    return dict(d=d, b=b, ub=ub, lb=lb, tod=tod, day=day, info=info, c=c, e=e, e3=e3, hi8=hi8, lo8=lo8, er=er, atr=a,
                mtod=mtod, mday=mday)


def signals(S, er_min=0.40, noise=True, t0=580, t1=900):
    """+1 / -1 / 0 per 5-minute candle."""
    w = (S["tod"] >= t0) & (S["tod"] <= t1) & np.isfinite(S["atr"]) & np.isfinite(S["ub"])
    with np.errstate(invalid="ignore"):
        up = w & (S["c"] > S["e"]) & (S["e"] > S["e3"]) & (S["c"] > S["hi8"]) & (S["er"] > er_min)
        dn = w & (S["c"] < S["e"]) & (S["e"] < S["e3"]) & (S["c"] < S["lo8"]) & (S["er"] > er_min)
        if noise:
            up &= S["c"] > S["ub"]
            dn &= S["c"] < S["lb"]
    return up.astype(int) - dn.astype(int)


def one_trade(S, i0, side, A, k_stop=2.0, k_trail=3.5, be=False, flat=955):
    """One bet from 1-minute index i0. Returns (profit in points before extra slip, R size in points, exit index, entry price)."""
    d = S["d"]
    dy = S["mday"][i0]
    m0, m1 = S["info"][int(dy)][2:4]
    i1 = m0 + int(np.searchsorted(S["mtod"][m0:m1], flat))
    if i1 <= i0:
        return None
    R = k_stop * A
    if side > 0:
        entry = d["ao"][i0]
        o, hi, lo = d["bo"][i0:i1], d["bh"][i0:i1], d["bl"][i0:i1]
        peak = np.r_[o[0], np.maximum.accumulate(hi)[:-1]]
        stop = np.full(len(o), entry - R)
        if k_trail:
            stop = np.maximum(stop, peak - k_trail * A)
        if be:
            stop = np.where(peak >= entry + R, np.maximum(stop, entry), stop)
        hit = lo <= stop
        if hit.any():
            j = int(np.argmax(hit))
            return min(stop[j], o[j]) - entry, R, i0 + j, entry
        px = d["bo"][i1] if i1 < m1 else d["bc"][i1 - 1]
        return px - entry, R, min(i1, m1 - 1), entry
    entry = d["bo"][i0]
    o, hi, lo = d["ao"][i0:i1], d["ah"][i0:i1], d["al"][i0:i1]
    peak = np.r_[o[0], np.minimum.accumulate(lo)[:-1]]
    stop = np.full(len(o), entry + R)
    if k_trail:
        stop = np.minimum(stop, peak + k_trail * A)
    if be:
        stop = np.where(peak <= entry - R, np.minimum(stop, entry), stop)
    hit = hi >= stop
    if hit.any():
        j = int(np.argmax(hit))
        return entry - max(stop[j], o[j]), R, i0 + j, entry
    px = d["ao"][i1] if i1 < m1 else d["ac"][i1 - 1]
    return entry - px, R, min(i1, m1 - 1), entry


def replay(S, sig, rng=None, **kw):
    """Walk the signals in time order, one bet at a time. Rows: (entry unix, side, points, R points, gap paid at entry, entry price)."""
    d, b = S["d"], S["b"]
    out = []
    busy_until = -1
    for bi in np.flatnonzero(sig):
        i0 = int(b["last"][bi]) + 1
        if i0 >= len(d["t"]) or i0 <= busy_until:
            continue
        if d["loc"][i0] - b["end"][bi] > 120 or S["mday"][i0] != S["day"][bi] or int(S["mday"][i0]) not in S["info"]:
            continue
        side = int(sig[bi]) if rng is None else (1 if rng.random() < 0.5 else -1)
        r = one_trade(S, i0, side, float(S["atr"][bi]), **kw)
        if r is None:
            continue
        pts, R, ix, entry = r
        out.append((int(d["t"][i0]), side, pts, R, d["ao"][i0] - d["bo"][i0], entry))
        busy_until = ix
    return np.array(out, dtype=np.float64).reshape(-1, 6)


def net(tr, slip=0.0):
    """Profit in R. slip = extra cost on EACH fill (2 fills a bet), as a multiple of the buy/sell gap paid at entry."""
    return (tr[:, 2] - 2 * slip * tr[:, 4]) / tr[:, 3]


def stats(tr, slip=0.0):
    if len(tr) == 0:
        return dict(n=0, R=0.0, win=0.0, pf=0.0, pts=0.0)
    r = net(tr, slip)
    g, l = r[r > 0].sum(), -r[r < 0].sum()
    return dict(n=len(r), R=float(r.sum()), win=float((r > 0).mean()), pf=float(g / l) if l else 9.99,
                r=r)


def year_of(tr):
    return np.array([dt.datetime.fromtimestamp(x, UTC).year for x in tr[:, 0]])


def table(name, tr, slips=(0.0, 0.5, 1.0), split=2020):
    y = year_of(tr) if len(tr) else np.array([])
    P(f"\n### {name}")
    P("| years | bets | won | R at today's gap | win $ per lose $ | R at 2x the gap | R at 3x the gap |")
    P("|---|---|---|---|---|---|---|")
    rows = [(f"before {split}", y < split), (f"{split} on", y >= split)] + [(str(int(v)), y == v) for v in np.unique(y)]
    for lab, m in rows:
        s = [stats(tr[m], x) for x in slips]
        if s[0]["n"] == 0:
            continue
        P(f"| {lab} | {s[0]['n']:,} | {s[0]['win'] * 100:.0f} in 100 | {s[0]['R']:+.1f} | {s[0]['pf']:.2f} | {s[1]['R']:+.1f} | {s[2]['R']:+.1f} |")


def drawdown(r):
    eq = np.cumsum(r)
    return float((np.maximum.accumulate(np.r_[0, eq]) - np.r_[0, eq]).max())


def exam_bets(tr, slip=0.0, risk=100.0):
    r = net(tr, slip)
    return [{"ev": i, "t": int(tr[i, 0]), "cost": risk, "pay": max(0.0, risk * (1 + r[i])), "sh": 0} for i in range(len(r))]


# ------------------------------------------------------------------ the paper's rule
def paper(S, cost=True):
    """Zarattini-Aziz-Barbon, current band + VWAP, looks every half hour, 1x. Returns (day ordinals, daily returns, bets)."""
    d, b = S["d"], S["b"]
    by_day = {}
    for bi in np.flatnonzero(np.isfinite(S["ub"]) & (S["tod"] % 30 == 0) & (S["tod"] >= 600) & (S["tod"] <= 930)):
        by_day.setdefault(int(S["day"][bi]), []).append(int(bi))
    days, rets, n = [], [], 0
    for dy in sorted(by_day):
        op, cl, m0, m1 = S["info"][dy]
        mt = S["mtod"][m0:m1]
        a0, a1 = m0 + int(np.searchsorted(mt, 570)), m0 + int(np.searchsorted(mt, 960))
        typ = (d["bh"][a0:a1] + d["bl"][a0:a1] + d["bc"][a0:a1]) / 3
        vw = np.cumsum(typ * d["v"][a0:a1]) / np.cumsum(d["v"][a0:a1])
        pos, entry, ret = 0, 0.0, 0.0
        buy = d["ao"] if cost else d["bo"]
        for bi in by_day[dy]:
            i = int(b["last"][bi])
            p, u, l, w = b["c"][bi], S["ub"][bi], S["lb"][bi], vw[i - a0]
            nx = min(i + 1, m1 - 1)
            if pos > 0 and p < max(u, w):
                ret += (d["bo"][nx] - entry) / op
                pos = 0
            elif pos < 0 and p > min(l, w):
                ret += (entry - buy[nx]) / op
                pos = 0
            if pos == 0 and p > u:
                pos, entry, n = 1, buy[nx], n + 1
            elif pos == 0 and p < l:
                pos, entry, n = -1, d["bo"][nx], n + 1
        if pos > 0:
            ret += (d["bc"][a1 - 1] - entry) / op
        elif pos < 0:
            ret += (entry - (d["ac"] if cost else d["bc"])[a1 - 1]) / op
        days.append(dy)
        rets.append(ret)
    return np.array(days), np.array(rets), n


def paper_table(name, S):
    P(f"\n### The paper's rule on {name}")
    P("| years | days | a year per 100, real gap | Sharpe, real gap | a year per 100, no cost | Sharpe, no cost | bets a day |")
    P("|---|---|---|---|---|---|---|")
    dy, r1, n1 = paper(S, True)
    _, r0, _ = paper(S, False)
    yr = np.array([dt.date.fromordinal(719163 + int(x)).year for x in dy])
    for lab, m in [("all", yr > 0), ("before 2020", yr < 2020), ("2020 on", yr >= 2020)]:
        if m.sum() < 30:
            continue
        f = lambda r: (r[m].mean() * 252 * 100, r[m].mean() / r[m].std() * 252 ** 0.5)
        P(f"| {lab} | {int(m.sum()):,} | {f(r1)[0]:+.1f} | {f(r1)[1]:.2f} | {f(r0)[0]:+.1f} | {f(r0)[1]:.2f} | {n1 / len(dy):.1f} |")


# ------------------------------------------------------------------ run
def run():
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    import exam
    S = prep("nas")
    d = S["d"]
    yrs = [dt.datetime.fromtimestamp(int(x), UTC).year for x in (d["t"][0], d["t"][-1])]
    P(f"Nasdaq 100 price bet: {len(d['t']):,} minutes, {yrs[0]}-{yrs[1]}, {len(S['info']):,} trading days, price {d['bc'][0]:,.0f} -> {d['bc'][-1]:,.0f}.")
    sig = signals(S)
    ver = {"P0 the post's rule": replay(S, sig),
           "P1 with breakeven at 1 R": replay(S, sig, be=True),
           "P2 simple exit (no trailing stop)": replay(S, sig, k_trail=0),
           "P3 without the noise boundary": replay(S, signals(S, noise=False))}
    for k, tr in ver.items():
        table(k, tr)
    p0 = ver["P0 the post's rule"]
    y = year_of(p0)
    for lab, m in (("before 2020", y < 2020), ("2020 on", y >= 2020)):
        s = stats(p0[m])
        if s["n"]:
            r = s["r"]
            top = np.sort(r)[::-1]
            k5 = max(1, len(r) // 20)
            P(f"\nP0 {lab}: {s['n']} bets, {s['n'] / max(1, len(np.unique(y[m]))):.0f} a year, R total {s['R']:+.1f}, deepest dip {drawdown(r):.1f} R, "
              f"without its best 1 in 20 bets {top[k5:].sum():+.1f} R, average R size {p0[m][:, 3].mean():.1f} points, "
              f"gap paid at entry {p0[m][:, 4].mean():.2f} points, buy bets {int((p0[m][:, 1] > 0).sum())} ({stats(p0[m][p0[m][:, 1] > 0])['R']:+.1f} R), "
              f"sell bets {int((p0[m][:, 1] < 0).sum())} ({stats(p0[m][p0[m][:, 1] < 0])['R']:+.1f} R)")
    P("\n### P4 coin flip (P0's moments, random direction, 200 runs)")
    for lab, lo, hi in (("before 2020", 0, 2020), ("2020 on", 2020, 9999)):
        tot = []
        for seed in range(200):
            tr = replay(S, sig, rng=np.random.default_rng(seed))
            yy = year_of(tr)
            tot.append(stats(tr[(yy >= lo) & (yy < hi)])["R"])
        tot = np.sort(tot)
        real = stats(p0[(y >= lo) & (y < hi)])["R"]
        P(f"{lab}: coin flips middle {np.median(tot):+.1f} R, best {tot[-1]:+.1f}, worst {tot[0]:+.1f}; the rule {real:+.1f} R beats {int((tot < real).sum())} of 200")
    P("\n### The shared exam, P0 on the years before 2020 (never seen by the post or the video)")
    pre = p0[y < 2020]
    exam.score(exam_bets(pre), "Nasdaq noise-filter intraday trend (forum post), the unseen years 2011-2019", tries=5,
               src="outside/nastrend.py run, backtest/nastrend.md", status="lead")
    P("\n-- 2020 on (the stretch it was tuned on), for comparison, not logged")
    exam.score(exam_bets(p0[y >= 2020]), "Nasdaq noise-filter trend, 2020 on", tries=5, log=False)
    paper_table("the Nasdaq 100 price bet", S)
    try:
        S2 = prep("spx")
        paper_table("the S&P 500 price bet", S2)
        table("P0 on the S&P 500 price bet", replay(S2, signals(S2)))
    except SystemExit as e:
        P(str(e))
    for lab, g in (("NO cost at all", 0.0), ("a fixed 1.0 point gap in every year (what a retail broker really charged)", 1.0)):
        Sx = prep("nas", gap=g)
        sx = signals(Sx)
        P(f"\n## Nasdaq with {lab}")
        for k, kw in (("P0 the post's rule", {}), ("P2 simple exit", {"k_trail": 0})):
            tr = replay(Sx, sx, **kw)
            yy = year_of(tr)
            P(f"{k}: before 2020 {stats(tr[yy < 2020])['R']:+.1f} R on {int((yy < 2020).sum())} bets (win $ per lose $ {stats(tr[yy < 2020])['pf']:.2f}); "
              f"2020 on {stats(tr[yy >= 2020])['R']:+.1f} R on {int((yy >= 2020).sum())} bets ({stats(tr[yy >= 2020])['pf']:.2f}); "
              + ", ".join(f"{int(v)} {stats(tr[yy == v])['R']:+.0f}" for v in np.unique(yy)))


def peek():
    """Probe out_nastrend_peek: is Dukascopy answering, how fast, and from which year?"""
    for key, sym in SYMS.items():
        for y in (2010, 2011, 2012, 2013, 2014, 2016, 2020, 2026):
            for side in ("BID", "ASK"):
                t0 = time.time()
                r = duka_day(sym, side, dt.date(y, 3, 10 + (dt.date(y, 3, 10).weekday() == 5) * 2 + (dt.date(y, 3, 10).weekday() == 6)))
                P(key, y, side, "failed" if r is None else len(r), f"{time.time() - t0:.1f}s", r[600][:5] if r and len(r) > 600 else "")


def selftest():
    c = np.arange(1.0, 60.0)
    assert abs(eff_ratio(c, 20)[-1] - 1.0) < 1e-9
    z = np.array([1.0, 2.0] * 30)
    assert eff_ratio(z, 20)[-1] == 0.0
    assert abs(ema(np.full(50, 7.0), 16)[-1] - 7.0) < 1e-12
    assert roll(np.arange(10.0), 3, np.max)[-1] == 9 and np.isnan(roll(np.arange(10.0), 3, np.max)[1])
    # a made-up day: one long bet stopped at -1 R, one that runs to the close
    n = 400
    loc = 20000 * 86400 + (570 + np.arange(n)) * 60
    px = np.full(n, 100.0)
    d = {k: px.copy() for k in ("bo", "bh", "bl", "bc")}
    d.update({k: px + 1.0 for k in ("ao", "ah", "al", "ac")})
    assert abs(net(np.array([[0, 1, 2.0, 4.0, 1.0, 100.0]]), 0.5)[0] - 0.25) < 1e-12
    d["t"] = loc
    d["loc"] = loc
    S = dict(d=d, mday=loc // 86400, mtod=(loc % 86400) // 60, info={20000: (100.0, 100.0, 0, n)})
    d["bl"][50] = 90.0
    pts, R, ix, entry = one_trade(S, 10, 1, 2.0)
    assert entry == 101.0 and R == 4.0 and ix == 50 and abs(pts + 4.0) < 1e-9, (pts, R, ix, entry)
    d["bl"][50] = 100.0
    pts, R, ix, entry = one_trade(S, 10, 1, 2.0)
    assert abs(pts + 1.0) < 1e-9 and ix == 385, (pts, ix)            # flat at 15:55, lost only the gap
    pts, R, ix, entry = one_trade(S, 10, -1, 2.0)
    assert abs(pts + 1.0) < 1e-9
    P("nastrend selftest ok")



if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "fetch2":
        fetch2(*sys.argv[2:])
    elif cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 2012)
    else:
        {"run": run, "selftest": selftest, "peek": peek}[cmd]()
