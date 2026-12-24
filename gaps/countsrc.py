#!/usr/bin/env python3
"""Gap 8: the public numbers themselves (airport passengers, tornado reports, Texas power load, world temperature,
mortgage quotes, measles).  probe gap_countsrc_all  -> bt_cache/gap_countsrc/<name>.json.gz   (raw text, no trading)"""
import datetime as dt
import io
import re
import sys
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

import khouse

DIR = "bt_cache/gap_countsrc"


def raw(u, tries=3):
    for i in range(tries):
        try:
            q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (compatible; research)"})
            with urllib.request.urlopen(q, timeout=60) as r:
                return r.read()
        except Exception as e:
            err = e
            if "404" in str(e) or "403" in str(e):
                break
            time.sleep(3 * (i + 1))
    print("  failed", u[:120], str(err)[:80], flush=True)
    return None


def text(u):
    b = raw(u)
    return b.decode("utf-8", "replace") if b else None


def save(n, o):
    khouse.wj(f"{DIR}/{n}.json.gz", o)


def tsa():
    out = {}
    for y in ("", "/2026", "/2025", "/2024", "/2023", "/2022"):
        h = text("https://www.tsa.gov/travel/passenger-volumes" + y) or ""
        for d, n in re.findall(r"<td[^>]*>\s*(\d{1,2}/\d{1,2}/\d{4})\s*</td>\s*<td[^>]*>\s*([\d,]+)\s*</td>", h):
            out[dt.datetime.strptime(d, "%m/%d/%Y").strftime("%Y-%m-%d")] = int(n.replace(",", ""))
        print("tsa", y, len(h), len(out))
    save("tsa", out)
    print(sorted(out.items())[-4:])


def torn():
    days, d = [], dt.date(2022, 1, 1)
    while d <= dt.date.today():
        days.append(d)
        d += dt.timedelta(1)

    def one(d):
        t = text(f"https://www.spc.noaa.gov/climo/reports/{d:%y%m%d}_rpts_torn.csv")
        return str(d), None if t is None else max(0, len([x for x in t.strip().splitlines() if x.strip()]) - 1)
    with ThreadPoolExecutor(5) as ex:
        out = dict(ex.map(one, days))
    m = text("https://www.spc.noaa.gov/climo/online/monthly/newm.html")
    save("torn", {"days": out, "page": m})
    print("tornado days", len(out), "missing", sum(v is None for v in out.values()), re.sub(r"<[^>]+>|\s+", " ", m or "")[:1500])


def temp():
    out = {}
    for k, u in {"era5": "https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv",
                 "giss": "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv",
                 "ncei": "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series/globe/tavg/land_ocean/1/0/1850-2026/data.csv",
                 "ncei2": "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series/globe/land_ocean/1/0/1850-2026/data.csv",
                 "ncei3": "https://www.ncei.noaa.gov/access/monitoring/climate-at-a-glance/global/time-series/globe/land_ocean/tavg/1/0/1850-2026/data.csv",
                 "cr": "https://climatereanalyzer.org/clim/t2_daily/json/era5_world_t2_day.json"}.items():
        out[k] = text(u)
        print(k, len(out[k] or ""), (out[k] or "")[:300].replace("\n", " / "), "...", (out[k] or "")[-200:].replace("\n", " / "))
    save("temp", out)


def ercot():
    out = {}
    h = text("https://www.ercot.com/gridinfo/load/load_hist") or ""
    links = re.findall(r'href="([^"]+\.(?:zip|xlsx?))"', h, re.I)
    print("ercot links", links[:12])
    for u in links[:3]:
        u = u if u.startswith("http") else "https://www.ercot.com" + u
        b = raw(u)
        if b:
            out[u] = b.hex()
            print(u, len(b))
    for k in ("loadForecastVsActual", "supply-demand"):
        t = text(f"https://www.ercot.com/api/1/services/read/dashboards/{k}.json")
        out[k] = t
        print(k, len(t or ""), (t or "")[:500])
    save("ercot", out)


def fred():
    out = {}
    for s in ("OBMMIC30YF", "MORTGAGE30US", "DGS10"):
        t = text(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2024-01-01")
        out[s] = t
        print(s, len(t or ""), (t or "")[-120:].replace("\n", " / "))
    save("fred", out)


def misc():
    out = {}
    for k, u in {"measles": "https://www.cdc.gov/wcms/vizdata/measles/MeaslesCasesYear.json", "measlesw": "https://www.cdc.gov/wcms/vizdata/measles/MeaslesCasesWeekly.json",
                 "fear": "https://production.dataviz.cnn.io/index/fearandgreed/graphdata/2025-01-01", "aaa": "https://gasprices.aaa.com/",
                 "pw": "https://portwatch.imf.org/pages/faqs", "steam": "https://store.steampowered.com/charts/topsellers/US"}.items():
        out[k] = text(u)
        print(k, len(out[k] or ""), re.sub(r"<[^>]+>|\s+", " ", out[k] or "")[:300])
    save("misc", out)


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "all"
    for n, f in (("tsa", tsa), ("temp", temp), ("fred", fred), ("misc", misc), ("ercot", ercot), ("torn", torn)):
        if a in ("all", n):
            try:
                f()
            except Exception as e:
                print(n, "FAILED", repr(e)[:200], flush=True)
