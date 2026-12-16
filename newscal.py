#!/usr/bin/env python3
"""News calendar for 2026 (16 Dec, Jan: "research this year's news and compare them to market effects ... to improve
our warning system"). PAPER ONLY, reads public pages.

    python3 newscal.py try            # probe nfx_newscal_try: which free calendar sources answer from Actions
    python3 newscal.py fetch          # probe nfx_newscal_fetch: FXStreet's calendar (high + medium impact, with
                                      # actual / forecast), 1 Jan 2025 to tomorrow -> bt_cache/nf/news/fxstreet.json.gz

Sources checked from Actions 16 Dec: FXStreet's calendar API answers (needs a fxstreet.com Referer), faireconomy only
has this week, ForexFactory / Investing / Myfxbook / DailyFX / BLS answer 403, TradingEconomics' guest key is gone.
"""
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.request

OUT = "bt_cache/nf/news/fxstreet.json.gz"
FXS = "https://calendar-api.fxstreet.com/en/api/v1/eventDates/{a}/{b}?volatilities={v}"
FXH = {"Referer": "https://www.fxstreet.com/", "Origin": "https://www.fxstreet.com"}

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def get(url, headers=None, data=None):
    h = {"User-Agent": UA, "Accept": "application/json, text/plain, */*"}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h, data=data)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.status, r.read()


SOURCES = [
    ("fxstreet", "https://calendar-api.fxstreet.com/en/api/v1/eventDates/2026-03-01T00:00:00Z/2026-03-08T00:00:00Z"
                 "?volatilities=HIGH", {"Referer": "https://www.fxstreet.com/", "Origin": "https://www.fxstreet.com"}),
    ("faireconomy_week", "https://nfs.faireconomy.media/ff_calendar_thisweek.json", None),
    ("faireconomy_last", "https://nfs.faireconomy.media/ff_calendar_lastweek.json", None),
    ("forexfactory", "https://www.forexfactory.com/calendar?week=mar1.2026", None),
    ("te_guest", "https://api.tradingeconomics.com/calendar/country/united%20states/2026-03-01/2026-03-08?c=guest:guest&f=json", None),
    ("myfxbook", "https://www.myfxbook.com/forex-economic-calendar", None),
    ("investing", "https://www.investing.com/economic-calendar/", None),
    ("dailyfx", "https://www.dailyfx.com/economic-calendar", None),
    ("fed_fomc", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm", None),
    ("bls_sched", "https://www.bls.gov/schedule/2026/home.htm", None),
    ("ecb", "https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html", None),
    ("mql5", "https://www.mql5.com/en/economic-calendar", None),
    ("fxempire", "https://www.fxempire.com/api/v1/en/economic-calendar?dateFrom=2026-03-01&dateTo=2026-03-08&timezone=UTC", None),
    ("nasdaq_econ", "https://api.nasdaq.com/api/calendar/economicevents?date=2026-03-06", {"Origin": "https://www.nasdaq.com"}),
]


def tryall():
    for name, url, h in SOURCES:
        try:
            st, raw = get(url, h)
            print(f"{name}: {st} {len(raw)} bytes :: {raw[:300]!r}", flush=True)
        except Exception as e:
            print(f"{name}: FAIL {type(e).__name__} {str(e)[:150]}", flush=True)


def fetch():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    rows = {}
    if os.path.exists(OUT):
        rows = {r["id"]: r for r in json.load(gzip.open(OUT, "rt"))}
    d = dt.datetime(2025, 1, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=2)
    while d < end:
        e = d + dt.timedelta(days=7)
        for v in ("HIGH", "MEDIUM"):
            url = FXS.format(a=d.strftime("%Y-%m-%dT%H:%M:%SZ"), b=e.strftime("%Y-%m-%dT%H:%M:%SZ"), v=v)
            for i in range(4):
                try:
                    st, raw = get(url, FXH)
                    for r in json.loads(raw):
                        r["vol"] = v
                        rows[r["id"]] = r
                    break
                except Exception as ex:
                    print("retry", d.date(), v, ex, flush=True)
                    time.sleep(3 + 5 * i)
            time.sleep(0.4)
        print(d.date(), len(rows), flush=True)
        d = e
    out = sorted(rows.values(), key=lambda r: r.get("dateUtc") or "")
    json.dump(out, gzip.open(OUT, "wt"))
    print("saved", len(out), "events; keys:", sorted(out[0].keys()) if out else None)
    for r in out[-5:]:
        print(json.dumps(r)[:400])


if __name__ == "__main__":
    {"try": tryall, "fetch": fetch}[sys.argv[1] if len(sys.argv) > 1 else "try"]()
