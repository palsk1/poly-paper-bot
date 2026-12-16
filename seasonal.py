"""Is December (or any time of year) a rough patch for the Kalshi 15-minute crypto bid? (14 Dec 2026, Jan:
"Is this normally a rough crypto period? Check history. I'm not talking events, I'm talking recurring human
psychology").

fetch  (Actions, probe nfx_seasonal_fetch): Binance 1-minute closes since 2018 for BTC ETH SOL XRP DOGE BNB from
       data.binance.vision (monthly zips + this month's daily zips), saved one .bin.gz a coin in bt_cache/nf/seas/
       (minute number, close). Resumable: months already saved are skipped.
report (local, after `python3 store.py pull bt_cache/nf/seas`): made-up 15-minute windows on the quarter hour
       (strike = the close just before the window, like Kalshi's start price), the real bot's cushion
       (bot.kmaker_z: distance / (last hour's 1-minute moves x price x sqrt(minutes left))) at each whole minute
       with 10..1 minutes left. A "signal" = the first look in a window at cushion 2.3+; a "flip" = the window
       still ends on the other side. Flip rate per 1,000 signals by calendar week, month, holiday stretch and
       year, plus plain jumpiness (average 1-minute move) and the share of hours with a big move. Writes the
       tables to backtest/seasonal.md below the <!-- tables --> line.
"""
import io, os, sys, zipfile, math, datetime as dt, urllib.request
from array import array
import gzip
try:
    import numpy as np
except ImportError:          # the fetch step on Actions has no numpy
    np = None

DIR = "bt_cache/nf/seas"
COINS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "DOGEUSDT", "BNBUSDT"]
BASE = "https://data.binance.vision/data/spot"
START = (2018, 1)
BAR = 2.3


def _get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read()
        except Exception as e:
            if getattr(e, "code", 0) == 404:
                return None
            if i == 2:
                print("fail", url, e)
                return None


def _parse(raw):
    z = zipfile.ZipFile(io.BytesIO(raw))
    out = []
    for line in z.read(z.namelist()[0]).decode().splitlines():
        p = line.split(",")
        if not p[0][:1].isdigit():
            continue
        t = int(p[0])
        if t > 10 ** 14:          # 2025+: microseconds
            t //= 1000
        out.append((t // 60000, float(p[4])))
    return out


def fetch():
    os.makedirs(DIR, exist_ok=True)
    today = dt.datetime.utcnow().date()
    for coin in COINS:
        path = f"{DIR}/{coin}.bin.gz"
        have = {}
        if os.path.exists(path):
            ms, cs = _read(path)
            have = dict(zip(ms, cs))
        done_months = {(dt.datetime.utcfromtimestamp(m * 60).year, dt.datetime.utcfromtimestamp(m * 60).month)
                       for m in list(have)[::5000]} if have else set()
        y, mo = START
        added = 0
        while (y, mo) < (today.year, today.month):
            key = (y, mo)
            if key not in done_months:               # months already saved are skipped
                raw = _get(f"{BASE}/monthly/klines/{coin}/1m/{coin}-1m-{y}-{mo:02d}.zip")
                if raw:
                    for m, c in _parse(raw):
                        have[m] = c
                    added += 1
            mo += 1
            if mo > 12:
                y, mo = y + 1, 1
        d0 = dt.date(today.year, today.month, 1)
        while d0 < today:
            raw = _get(f"{BASE}/daily/klines/{coin}/1m/{coin}-1m-{d0.isoformat()}.zip")
            if raw:
                for m, c in _parse(raw):
                    have[m] = c
            d0 += dt.timedelta(days=1)
        ms = sorted(have)
        cs = [have[m] for m in ms]
        with gzip.open(path, "wb") as f:
            f.write(array("q", [len(ms)]).tobytes() + array("q", ms).tobytes() + array("d", cs).tobytes())
        print(coin, "months added", added, "rows", len(ms),
              dt.datetime.utcfromtimestamp(ms[0] * 60), "->", dt.datetime.utcfromtimestamp(ms[-1] * 60), flush=True)


def _read(path):
    """(minutes, closes) lists from a coin file: 8-byte count, int64 minute numbers, float64 closes."""
    raw = gzip.open(path).read()
    n = array("q", raw[:8])[0]
    ms, cs = array("q"), array("d")
    ms.frombytes(raw[8:8 + 8 * n]); cs.frombytes(raw[8 + 8 * n:8 + 16 * n])
    return ms.tolist(), cs.tolist()


# ---------------------------------------------------------------- report

def load(coin):
    ms, cs = _read(f"{DIR}/{coin}.bin.gz")
    m, c = np.array(ms, dtype=np.int64), np.array(cs)
    # put on a full minute grid (forward-fill short gaps; long gaps stay NaN)
    full = np.full(m[-1] - m[0] + 1, np.nan)
    full[m - m[0]] = c
    return int(m[0]), full


def windows(coin):
    """One row per 15-minute window: (start minute, flag 5-10 min look signal, flip, flag 1-5 signal, flip,
    rms 1-min move of the window, cushion at signal)."""
    m0, px = load(coin)
    lr = np.diff(np.log(px), prepend=np.nan)            # lr[i] = move into minute i (close i vs close i-1)
    sq = np.where(np.isnan(lr), 0.0, lr * lr)
    ok = np.where(np.isnan(lr), 0, 1)
    csq = np.concatenate([[0], np.cumsum(sq)])
    cok = np.concatenate([[0], np.cumsum(ok)])
    first = (-m0) % 15
    starts = np.arange(first + 61, len(px) - 15, 15)     # index of the first minute of each window
    rows = []
    for s in starts:
        k = s - 1                                       # strike = close of the minute before
        strike = px[k]
        end = px[s + 14]
        if not (strike > 0 and end > 0):
            continue
        res = []
        for lo, hi in ((5, 10), (1, 4)):
            sig = None
            for left in range(hi, lo - 1, -1):          # minutes left after close of minute s+14-left
                i = s + 14 - left
                p = px[i]
                n = cok[i + 1] - cok[i - 59]
                if not (p > 0) or n < 30:
                    continue
                sd = math.sqrt((csq[i + 1] - csq[i - 59]) / n)
                if sd <= 0:
                    continue
                z = (p - strike) / (sd * p * math.sqrt(left))
                if abs(z) >= BAR:
                    sig = (z, (end - strike) * np.sign(z) < 0)
                    break
            res.append(sig)
        w = lr[s:s + 15]
        w = w[~np.isnan(w)]
        rms = float(np.sqrt(np.mean(w * w))) if len(w) > 10 else np.nan
        rows.append((m0 + s, res[0], res[1], rms))
    return rows


def label_holiday(d):
    md = (d.month, d.day)
    if (12, 1) <= md <= (12, 14):
        return "1-14 Dec"
    if (12, 15) <= md <= (12, 23):
        return "15-23 Dec"
    if (12, 24) <= md <= (12, 31) or md <= (1, 1):
        return "24 Dec-1 Jan"
    if (1, 2) <= md <= (1, 14):
        return "2-14 Jan"
    return "rest of year"


def report():
    import collections
    per = collections.defaultdict(lambda: [0, 0, 0, 0, 0.0, 0])   # key -> sig510, flip510, sig14, flip14, rms sum, n
    cache = {}
    for coin in COINS:
        if not os.path.exists(f"{DIR}/{coin}.bin.gz"):
            continue
        rows = windows(coin)
        cache[coin] = rows
        print(coin, len(rows), "windows", flush=True)
        for mstart, a, b, rms in rows:
            t = dt.datetime.utcfromtimestamp(mstart * 60)
            d = t.date()
            wk = min(d.isocalendar()[1], 52)
            keys = [("week", wk), ("month", d.month), ("hol", label_holiday(d)), ("year", d.year),
                    ("yearhol", (d.year if d.month > 1 or d.day > 14 else d.year - 1, label_holiday(d))),
                    ("coin", coin), ("all", "all"), ("dec_year", (d.year, d.month == 12 and d.day <= 14)),
                    ("week_year", (d.year, wk)) ]
            for k in keys:
                r = per[k]
                if a:
                    r[0] += 1; r[1] += a[1]
                if b:
                    r[2] += 1; r[3] += b[1]
                if rms == rms:
                    r[4] += rms; r[5] += 1
    out = []

    def line(name, r):
        f1 = 1000 * r[1] / r[0] if r[0] else float("nan")
        f2 = 1000 * r[3] / r[2] if r[2] else float("nan")
        both = 1000 * (r[1] + r[3]) / (r[0] + r[2]) if r[0] + r[2] else float("nan")
        mv = 10000 * r[4] / r[5] if r[5] else float("nan")
        return f"| {name} | {r[0]+r[2]:,} | {both:.2f} | {f1:.2f} | {f2:.2f} | {mv:.1f} |"

    hdr = ("| {} | signals | flips per 1,000 (all) | with 5-10 min left | with 1-4 min left | usual 1-min move "
           "(cents per $100) |\n|---|---|---|---|---|---|")
    allr = per[("all", "all")]
    out.append("## Whole history\n\n" + hdr.format("") + "\n" + line("all coins, all years", allr))
    out.append("\n## By coin\n\n" + hdr.format("coin") + "\n" +
               "\n".join(line(c, per[("coin", c)]) for c in COINS if ("coin", c) in per))
    out.append("\n## By month (all years)\n\n" + hdr.format("month") + "\n" +
               "\n".join(line(dt.date(2000, m, 1).strftime("%b"), per[("month", m)]) for m in range(1, 13)))
    out.append("\n## Holiday stretches (all years)\n\n" + hdr.format("stretch") + "\n" +
               "\n".join(line(h, per[("hol", h)]) for h in
                         ["1-14 Dec", "15-23 Dec", "24 Dec-1 Jan", "2-14 Jan", "rest of year"]))
    out.append("\n## By calendar week (all years; week 52 includes 53)\n\n" + hdr.format("week") + "\n" +
               "\n".join(line(str(w), per[("week", w)]) for w in range(1, 53)))
    out.append("\n## Each year: 1-14 Dec against the rest of that year\n\n"
               "| year | 1-14 Dec flips per 1,000 | rest of year | 1-14 Dec move | rest move |\n|---|---|---|---|---|")
    for y in sorted({k[1][0] for k in per if k[0] == "dec_year"}):
        a, b = per.get(("dec_year", (y, True))), per.get(("dec_year", (y, False)))
        if not a or not b or not a[0] + a[2]:
            continue
        fa = 1000 * (a[1] + a[3]) / (a[0] + a[2]); fb = 1000 * (b[1] + b[3]) / (b[0] + b[2])
        out.append(f"| {y} | {fa:.2f} ({a[0]+a[2]:,}) | {fb:.2f} | {10000*a[4]/a[5]:.1f} | {10000*b[4]/b[5]:.1f} |")
    out.append("\n## Each winter: holiday stretches by year\n\n| winter | 1-14 Dec | 15-23 Dec | 24 Dec-1 Jan | 2-14 Jan | rest of that year |\n|---|---|---|---|---|---|")
    for y in sorted({k[1][0] for k in per if k[0] == "yearhol"}):
        cells = []
        for h in ["1-14 Dec", "15-23 Dec", "24 Dec-1 Jan", "2-14 Jan", "rest of year"]:
            r = per.get(("yearhol", (y, h)))
            cells.append(f"{1000*(r[1]+r[3])/(r[0]+r[2]):.2f}" if r and r[0] + r[2] > 200 else "-")
        out.append(f"| {y} | " + " | ".join(cells) + " |")
    out.append("\n## By year\n\n" + hdr.format("year") + "\n" +
               "\n".join(line(str(y), per[("year", y)]) for y in sorted(k[1] for k in per if k[0] == "year")))
    # how unusual are weeks: spread of the weekly flip rate across all (year, week) cells
    wy = [(k[1], r) for k, r in per.items() if k[0] == "week_year" and r[0] + r[2] >= 300]
    rates = sorted(1000 * (r[1] + r[3]) / (r[0] + r[2]) for _, r in wy)
    if rates:
        q = lambda p: rates[int(p * (len(rates) - 1))]
        out.append(f"\n## How much single weeks swing anyway\n\n{len(rates)} weeks (one coin pool, 300+ signals): "
                   f"middle {q(0.5):.2f} flips per 1,000, quiet fifth below {q(0.2):.2f}, rough fifth above "
                   f"{q(0.8):.2f}, worst tenth above {q(0.9):.2f}.\n")
        recent = sorted(((k, 1000 * (r[1] + r[3]) / (r[0] + r[2]), r[0] + r[2]) for k, r in wy), key=lambda x: x[0])[-8:]
        out.append("Last weeks in the data: " + ", ".join(f"{y}-w{w} {v:.2f} ({n:,})" for (y, w), v, n in recent))
    # do rough weeks come in runs? each week against the 13 weeks before it, then the week after
    wk = collections.defaultdict(lambda: [0, 0])
    for coin, rows in cache.items():
        for mstart, a, b, rms in rows:
            k = (dt.datetime.utcfromtimestamp(mstart * 60).date() - dt.date(2018, 1, 1)).days // 7
            for sgn in (a, b):
                if sgn:
                    wk[k][0] += 1; wk[k][1] += sgn[1]
    rate = {k: 1000 * v[1] / v[0] for k, v in wk.items() if v[0] >= 300}
    pr = []
    for k in sorted(rate):
        prev = [rate[j] for j in range(k - 13, k) if j in rate]
        if len(prev) >= 10 and k + 1 in rate:
            base = sum(prev) / len(prev)
            pr.append((rate[k] / base, rate[k + 1] / base))
    out.append("\n\n## Do rough weeks come in runs?\n\nEach week (all coins) against its own last 13 weeks, and the "
               "week after it against the same yardstick.\n\n| this week vs usual | weeks | next week vs usual |\n|---|---|---|")
    for lo, hi, nm in ((0, 0.7, "under 0.7x (calm)"), (0.7, 1.3, "0.7-1.3x (normal)"), (1.3, 1.6, "1.3-1.6x"),
                       (1.6, 99, "1.6x or more (rough)")):
        ys = [b for a, b in pr if lo <= a < hi]
        if ys:
            out.append(f"| {nm} | {len(ys)} | {sum(ys)/len(ys):.2f}x |")
    text = "\n".join(out) + "\n"
    path = "backtest/seasonal.md"
    head = open(path).read().split("<!-- tables -->")[0] if os.path.exists(path) else "# Seasonal check\n\n"
    open(path, "w").write(head + "<!-- tables -->\n\n" + text)
    print(text)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"fetch": fetch, "report": report}[cmd]()
