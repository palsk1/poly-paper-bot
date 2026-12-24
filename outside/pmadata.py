"""What is in Jon Becker's free "prediction-market-analysis" dataset, and does it add history we lack? (18 Dec 2026)

Jan asked (18 Dec): "does this help us? https://github.com/Jon-Becker/prediction-market-analysis".
The repo (MIT) points to one 36 GB file, data.tar.zst on s3.jbecker.dev: Parquet files of every Kalshi
market + trade (taken from Kalshi's public /markets and /markets/trades, markets with 100+ contracts) and
every Polymarket fill read from the Polygon chain. We treat it as DATA only: none of its code is run.

    python3 outside/pmadata.py scan     # probe out_pmadata_scan (Actions; Claude's workspace can't reach the host)

`scan` streams the file once (curl | zstd -d | Python tarfile, nothing big lands on disk) and:
  * lists every file with its size (by folder),
  * Kalshi markets: per series count, first open, last close, newest fetch time,
  * Kalshi trades: per series trades, contracts, first / last trade time, markets with trades;
    and saves the trades of the series our bots use (every *15M series, KXTEMP*, KXHIGH*, hourly crypto)
    to bt_cache/out_pmadata/ktr_<series>.parquet (ticker, count, yes_price, taker_side, created_time),
  * Kalshi markets of those series to bt_cache/out_pmadata/kmk_ours.parquet,
  * Polymarket markets: totals, first / last created, crypto up/down windows by kind,
  * Polymarket fills: block range of each file (Parquet stats only) -> dates via the blocks table.
Writes bt_cache/out_pmadata/scan.json (the summary) and prints it.
"""
import io
import json
import os
import re
import subprocess
import sys
import tarfile
from collections import defaultdict

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

URL = os.environ.get("PMA_URL", "https://s3.jbecker.dev/data.tar.zst")
OUT = "bt_cache/out_pmadata"


class Resumable(io.RawIOBase):
    """The download as one long read; when the connection breaks (the first run died at ~17 min with an
    HTTP/2 error) it reconnects with a Range request from the byte it had reached."""

    def __init__(self, url):
        self.url, self.pos, self.resp, self.fails = url, 0, None, 0

    def readable(self):
        return True

    def _open(self):
        import urllib.request
        req = urllib.request.Request(self.url, headers={"User-Agent": "Mozilla/5.0", "Range": f"bytes={self.pos}-"})
        self.resp = urllib.request.urlopen(req, timeout=60)
        if self.pos and self.resp.status != 206:
            raise SystemExit(f"server ignored the Range request (status {self.resp.status}); can't resume")

    def readinto(self, b):
        import time
        while True:
            try:
                if self.resp is None:
                    self._open()
                n = self.resp.readinto(b)
                if n == 0 and self.resp.length not in (None, 0):
                    raise IOError("short read")
                self.pos += n
                return n
            except Exception as e:
                self.fails += 1
                print(f"download: reconnect at {self.pos / 1e9:.2f} GB after {str(e)[:80]} (#{self.fails})", flush=True)
                if self.fails > 200:
                    raise
                self.resp = None
                time.sleep(min(60, 3 * self.fails))


def series_of(ticker):
    return (ticker or "").split("-")[0]


def ours(series):
    return (series.endswith("15M") or series.startswith("KXTEMP") or series.startswith("KXHIGH")
            or series in ("KXBTCD", "KXETHD", "KXSOLD", "KXXRPD", "KXBNBD", "KXHYPED"))


def iso(v):
    return None if v is None else str(v)[:19]


def mn(a, b):
    return b if a is None or (b is not None and b < a) else a


def mx(a, b):
    return b if a is None or (b is not None and b > a) else a


def scan():
    os.makedirs(OUT, exist_ok=True)
    if os.environ.get("PMA_DEC") == "cat":                 # offline self-test: plain tar
        src = open(URL.replace("file://", ""), "rb")
    else:
        import zstandard
        src = zstandard.ZstdDecompressor().stream_reader(Resumable(URL), read_size=1 << 20)
    tf = tarfile.open(fileobj=src, mode="r|")
    folders = defaultdict(lambda: [0, 0])          # folder -> [files, bytes]
    kmk = {}                                       # series -> {n, open_min, close_max, fetched_max, finalized}
    ktr = {}                                       # series -> {trades, contracts, first, last, tickers}
    tick_seen = defaultdict(set)
    writers = {}
    kmk_ours = []
    pm = {"markets": 0, "created_min": None, "created_max": None, "fetched_max": None, "end_max": None}
    pm_kinds = defaultdict(lambda: {"n": 0, "end_min": None, "end_max": None})
    pm_blocks = {"files": 0, "rows": 0, "min": None, "max": None}
    blocks = []                                    # (block, ts) samples
    names_sample = defaultdict(list)
    n = 0
    for m in tf:
        if not m.isfile() or m.name.split('/')[-1].startswith('._'):   # skip macOS '._' shadow files
            continue
        n += 1
        parts = m.name.split("/")
        folder = "/".join(parts[:-1])
        folders[folder][0] += 1
        folders[folder][1] += m.size
        if len(names_sample[folder]) < 3:
            names_sample[folder].append(parts[-1])
        if n % 500 == 0:
            print(f"... {n} files, now {m.name}", flush=True)
        if not m.name.endswith(".parquet"):
            continue
        is_kmk = "/kalshi/markets/" in m.name
        is_ktr = "/kalshi/trades/" in m.name
        is_pmk = "/polymarket/markets/" in m.name
        is_pbl = "/polymarket/blocks/" in m.name
        is_ptr = "/polymarket/trades/" in m.name or "/polymarket/legacy" in m.name
        if not (is_kmk or is_ktr or is_pmk or is_pbl or is_ptr):
            continue
        try:
            buf = io.BytesIO(tf.extractfile(m).read())
            if is_ptr:                                     # only the block range, from the file's stats
                f = pq.ParquetFile(buf)
                pm_blocks["files"] += 1
                pm_blocks["rows"] += f.metadata.num_rows
                names = f.schema_arrow.names
                if "block_number" in names:
                    ci = names.index("block_number")
                    for rg in range(f.metadata.num_row_groups):
                        st = f.metadata.row_group(rg).column(ci).statistics
                        if st is not None and st.has_min_max:
                            pm_blocks["min"] = mn(pm_blocks["min"], int(st.min))
                            pm_blocks["max"] = mx(pm_blocks["max"], int(st.max))
                continue
            t = pq.read_table(buf)
        except Exception as e:
            print("skip", m.name, str(e)[:120])
            continue
        if is_kmk:
            d = t.select([c for c in ("ticker", "event_ticker", "status", "result", "volume", "open_time",
                                      "close_time", "created_time", "_fetched_at") if c in t.column_names]).to_pylist()
            for r in d:
                s = series_of(r.get("event_ticker") or r.get("ticker"))
                k = kmk.setdefault(s, {"n": 0, "open_min": None, "close_max": None, "fetched_max": None, "settled": 0})
                k["n"] += 1
                k["open_min"] = mn(k["open_min"], iso(r.get("open_time")))
                k["close_max"] = mx(k["close_max"], iso(r.get("close_time")))
                k["fetched_max"] = mx(k["fetched_max"], iso(r.get("_fetched_at")))
                if r.get("result") in ("yes", "no"):
                    k["settled"] += 1
                if ours(s):
                    kmk_ours.append({c: (iso(r[c]) if c.endswith("_time") or c == "_fetched_at" else r[c])
                                     for c in r})
        elif is_ktr:
            ser = pc.split_pattern(t.column("ticker"), "-", max_splits=1)
            ser = pc.list_element(ser, 0)
            t = t.append_column("series", ser)
            for s in pc.unique(ser).to_pylist():
                sub = t.filter(pc.equal(t.column("series"), s))
                k = ktr.setdefault(s, {"trades": 0, "contracts": 0, "first": None, "last": None})
                k["trades"] += sub.num_rows
                k["contracts"] += int(pc.sum(sub.column("count")).as_py() or 0)
                mm = pc.min_max(sub.column("created_time")).as_py()
                k["first"] = mn(k["first"], iso(mm["min"]))
                k["last"] = mx(k["last"], iso(mm["max"]))
                if ours(s):
                    tick_seen[s].update(pc.unique(sub.column("ticker")).to_pylist())
                    keep = sub.select(["ticker", "count", "yes_price", "taker_side", "created_time"])
                    if s not in writers:
                        writers[s] = pq.ParquetWriter(f"{OUT}/ktr_{s}.parquet", keep.schema, compression="zstd")
                    try:
                        writers[s].write_table(keep.cast(writers[s].schema))
                    except Exception as e:
                        print("write skip", s, str(e)[:120])
        elif is_pmk:
            d = t.select([c for c in ("slug", "created_at", "end_date", "_fetched_at", "closed")
                          if c in t.column_names]).to_pylist()
            for r in d:
                pm["markets"] += 1
                pm["created_min"] = mn(pm["created_min"], iso(r.get("created_at")))
                pm["created_max"] = mx(pm["created_max"], iso(r.get("created_at")))
                pm["fetched_max"] = mx(pm["fetched_max"], iso(r.get("_fetched_at")))
                pm["end_max"] = mx(pm["end_max"], iso(r.get("end_date")))
                mt = re.match(r"^(btc|eth|sol|xrp|bitcoin|ethereum|solana)-(updown|up-or-down)-?(5m|15m|1h|4h)?", r.get("slug") or "")
                if mt:
                    kk = pm_kinds[f"{mt.group(1)}-{mt.group(3) or 'other'}"]
                    kk["n"] += 1
                    kk["end_min"] = mn(kk["end_min"], iso(r.get("end_date")))
                    kk["end_max"] = mx(kk["end_max"], iso(r.get("end_date")))
        elif is_pbl:
            cols = t.column_names
            if "block_number" in cols and "timestamp" in cols:
                b = t.column("block_number").to_pylist()
                ts = t.column("timestamp").to_pylist()
                for i in range(0, len(b), max(1, len(b) // 50)):
                    blocks.append((int(b[i]), str(ts[i])))
                if b:
                    blocks.append((int(b[-1]), str(ts[-1])))
    for w in writers.values():
        w.close()
    if kmk_ours:
        pq.write_table(pa.Table.from_pylist(kmk_ours), f"{OUT}/kmk_ours.parquet", compression="zstd")
    blocks.sort()

    def bdate(bn):
        if bn is None or not blocks:
            return None
        best = min(blocks, key=lambda x: abs(x[0] - bn))
        return f"{best[1][:19]} (nearest sampled block {best[0]}, {bn - best[0]:+d} blocks, ~2 s each)"

    for s in tick_seen:
        ktr[s]["markets_with_trades"] = len(tick_seen[s])
    res = {"files": n, "folders": {k: {"files": v[0], "mb": round(v[1] / 1e6), "sample": names_sample[k]}
                                   for k, v in sorted(folders.items())},
           "kalshi_markets_series": len(kmk),
           "kalshi_markets_newest_fetch": max((v["fetched_max"] or "" for v in kmk.values()), default=None),
           "kalshi_ours_markets": {s: v for s, v in sorted(kmk.items()) if ours(s)},
           "kalshi_ours_trades": {s: v for s, v in sorted(ktr.items()) if ours(s)},
           "kalshi_top_trade_series": dict(sorted(((s, v) for s, v in ktr.items()),
                                                  key=lambda x: -x[1]["contracts"])[:40]),
           "kalshi_trades_all": {"trades": sum(v["trades"] for v in ktr.values()),
                                 "first": min((v["first"] or "9" for v in ktr.values()), default=None),
                                 "last": max((v["last"] or "" for v in ktr.values()), default=None)},
           "polymarket_markets": pm, "polymarket_crypto_windows": dict(pm_kinds),
           "polymarket_fills": {**pm_blocks, "first_date": bdate(pm_blocks["min"]), "last_date": bdate(pm_blocks["max"])},
           "blocks_range": [blocks[0], blocks[-1]] if blocks else None}
    with open(f"{OUT}/scan.json", "w") as f:
        json.dump(res, f, indent=1, default=str)
    print(json.dumps(res, indent=1, default=str))
    for fn in sorted(os.listdir(OUT)):
        print(f"{fn}: {os.path.getsize(os.path.join(OUT, fn)) / 1e6:.1f} MB")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scan"
    if cmd == "scan":
        scan()
    else:
        print(__doc__)
