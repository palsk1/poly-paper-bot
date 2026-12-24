#!/usr/bin/env python3
"""Gap hunt idea 2: daily high / low temperature, bet on what the thermometer has all but settled. PAPER RESEARCH ONLY.

Remote (GitHub Actions, probe gap_temp_<what>):  obs [start end] | peek | trades <file> ...
Files live in bt_cache/gap_temp/ (release gap-store).
"""
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.parse
import urllib.request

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


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
