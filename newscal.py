#!/usr/bin/env python3
"""News calendar for 2026 (16 Dec, Jan: "research this year's news and compare them to market effects ... to improve
our warning system"). PAPER ONLY, reads public pages.

    python3 newscal.py try            # probe nfx_newscal_try: which free calendar sources answer from Actions
"""
import json
import sys
import urllib.request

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


if __name__ == "__main__":
    {"try": tryall}[sys.argv[1] if len(sys.argv) > 1 else "try"]()
