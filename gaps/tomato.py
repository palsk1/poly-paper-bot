#!/usr/bin/env python3
"""Gap 9: Rotten Tomatoes score markets (Kalshi KXRT). Research only, no orders.
  probe gap_tomato_peek     what series there are, rules text, which free review-count sources a script may read
  probe gap_tomato_list     every KXRT market (settled + open) -> bt_cache/gap_tomato/markets.json.gz
  probe gap_tomato_tapes    hourly quotes + full trade lists of settled markets
  probe gap_tomato_wiki     score + review count from the revision history of each film's Wikipedia article
  probe gap_tomato_way      the same from the Internet Archive's copies of the film's page
"""
import collections, concurrent.futures as cf, gzip, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error

import bot
import khouse
import yesno

DIR = "bt_cache/gap_tomato"
UA = "Mozilla/5.0 (compatible; research-script/1.0)"
kget = yesno.kget


def rj(n, d=None):
    try:
        with gzip.open(f"{DIR}/{n}.json.gz", "rt") as h:
            return json.load(h)
    except OSError:
        return d


def wj(n, o):
    os.makedirs(DIR, exist_ok=True)
    with gzip.open(f"{DIR}/{n}.json.gz", "wt") as h:
        json.dump(o, h)


def web(url, tries=3, n=None, timeout=40):
    for i in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"}), timeout=timeout)
            b = r.read()
            if b[:2] == b"\x1f\x8b":
                b = gzip.decompress(b)
            return b.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 503, 504, 502) and i < tries - 1:
                time.sleep(8 * (i + 1))
                continue
            raise
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(4 * (i + 1))


def peek():
    for s in kget("/series", {}).get("series") or []:
        t = json.dumps(s)
        if re.search(r"rotten|tomato|KXRT\b|metacritic", t, re.I):
            print("SERIES", s.get("ticker"), s.get("title"), s.get("category"), s.get("fee_type"), s.get("fee_multiplier"), s.get("frequency"),
                  [x.get("url") for x in s.get("settlement_sources") or []], s.get("contract_terms_url"))
    print("cutoff", kget("/historical/cutoff"))
    for st in ("open", "settled"):
        r = kget("/markets", {"series_ticker": "KXRT", "status": st, "limit": 3})
        for m in (r.get("markets") or [])[:2]:
            print(st, json.dumps(m)[:3500])
    r = kget("/historical/markets", {"series_ticker": "KXRT", "limit": 3})
    for m in (r.get("markets") or [])[:1]:
        print("hist", json.dumps(m)[:3000])
    def t(name, u, n=600):
        try:
            b = web(u, tries=1)
            print(f"\n== {name}: {len(b)} bytes\n{b[:n]}")
            return b
        except Exception as e:
            print(f"\n== {name}: {str(e)[:200]}")
    t("rt robots", "https://www.rottentomatoes.com/robots.txt", 3000)
    t("wayback robots", "https://web.archive.org/robots.txt", 600)
    t("cdx", "https://web.archive.org/cdx/search/cdx?url=rottentomatoes.com/m/superman_2025&output=json&fl=timestamp,statuscode,digest&collapse=timestamp:10&from=202506&to=202508&limit=300", 5000)
    t("wiki", "https://en.wikipedia.org/w/api.php?action=query&prop=revisions&titles=Superman_(2025_film)&rvlimit=20&rvprop=timestamp|size&rvstart=2025-07-12T00:00:00Z&rvdir=older&format=json", 1500)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
