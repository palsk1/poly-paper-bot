#!/usr/bin/env python3
"""Gap 9: Rotten Tomatoes score markets (Kalshi KXRT). Research only, no orders.
  probe gap_tomato_peek     what series there are, rules text, which free review-count sources a script may read
  probe gap_tomato_listing     every KXRT market (settled + open) -> bt_cache/gap_tomato/markets.json.gz
  probe gap_tomato_tapes    hourly quotes + full trade lists of settled markets
  probe gap_tomato_wiki     score + review count from the revision history of each film's Wikipedia article
  probe gap_tomato_way      the same from the Internet Archive's copies of the film's page
"""
import collections, concurrent.futures as cf, gzip, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error

import bot
import khouse
import yesno
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))          # khouse / yesno replace the first entry

list_ = list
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
                ra = e.headers.get("Retry-After") or ""
                time.sleep(min(300, int(ra)) if ra.isdigit() and int(ra) else 20 * (i + 1))      # do what the site asks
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


def rt_series():
    out = {}
    for s in kget("/series", {}).get("series") or []:
        u = s.get("contract_terms_url") or ""
        if re.search(r"/(RT|RTTV)\.pdf", u) or s.get("ticker") in ("KXRT", "RT", "KXRTTV"):
            out[s["ticker"]] = {"title": s.get("title"), "fee": s.get("fee_type"), "terms": u}
    return out


def listing():
    ser, out = rt_series(), {}
    for tk in ser:
        for path, st in (("/markets", "settled"), ("/markets", "open"), ("/markets", "closed"), ("/historical/markets", None)):
            cur = None
            while True:
                p = {"series_ticker": tk, "limit": 1000}
                if st:
                    p["status"] = st
                if cur:
                    p["cursor"] = cur
                try:
                    r = kget(path, p)
                except Exception as e:
                    print("fail", tk, path, str(e)[:80])
                    break
                got = r.get("markets") or []
                for m in got:
                    if m.get("event_ticker", "").split("-")[0] != tk and m.get("series_ticker") not in (None, tk):
                        continue
                    ot, ct = yesno.iso_ts(m.get("open_time")), yesno.iso_ts(m.get("close_time"))
                    out[m["ticker"]] = {"t": m["ticker"], "ev": m["event_ticker"], "s": tk, "q": m.get("title"), "w": m.get("yes_sub_title"),
                        "k": m.get("floor_strike"), "k2": m.get("cap_strike"), "ty": m.get("strike_type"), "open": ot, "close": ct,
                        "occ": yesno.iso_ts(m.get("occurrence_datetime")), "exp": yesno.iso_ts(m.get("expected_expiration_time")), "lat": yesno.iso_ts(m.get("latest_expiration_time")), "res": m.get("result"),
                        "val": m.get("expiration_value"), "rules": m.get("rules_primary"), "r2": (m.get("rules_secondary") or "")[:900],
                        "vol": bot.fnum(m.get("volume_fp") or m.get("volume"), 0), "st": m.get("status")}
                cur = r.get("cursor")
                if not cur or not got:
                    break
    wj("markets", {"series": ser, "markets": out})
    ev = collections.defaultdict(lambda: [])
    for m in out.values():
        ev[m["ev"]].append(m)
    print(len(ser), "series", len(out), "markets", len(ev), "events")
    by = collections.Counter(time.strftime("%Y-%m", time.gmtime(v[0]["close"])) for v in ev.values())
    print(sorted(by.items()))
    for e, v in sorted(ev.items(), key=lambda kv: kv[1][0]["close"])[-40:]:
        print(e, v[0]["q"], len(v), time.strftime("%m-%d %H:%M", time.gmtime(v[0]["open"])), time.strftime("%m-%d %H:%M", time.gmtime(v[0]["close"])), v[0]["val"], round(sum(m["vol"] for m in v)))


def tape(m):
    a, b = m["open"], m["close"]
    cs = []
    for path in (f"/series/{m['s']}/markets/{m['t']}/candlesticks", f"/historical/markets/{m['t']}/candlesticks"):
        try:
            r = kget(path, {"start_ts": int(a - 3600), "end_ts": int(b), "period_interval": 60})
        except Exception:
            continue
        for c in r.get("candlesticks") or []:
            t, bid, ask = yesno.k_candle(c)
            cs.append([t, bid, ask])
        if cs:
            break
    tr, done, path = khouse.trades_span(m["t"], a, b, 400)
    tr.sort()
    return m["t"], {"c": cs, "tr": tr, "full": done, "p": path}


def tapes(mins="50", part="0", parts="1"):
    """One shard per event batch; skips what is there. Fetches settled markets of all RT series, newest events first."""
    T0, ms = time.time(), rj("markets")["markets"]
    ev = collections.defaultdict(dict)
    for k, m in ms.items():
        if m["res"] in ("yes", "no"):
            ev[m["ev"]][k] = m
    evs = sorted(ev, key=lambda e: -max(m["close"] for m in ev[e].values()))
    evs = [e for i, e in enumerate(evs) if i % int(parts) == int(part)]
    name = f"tapes_{part}"
    got = rj(name, {}) or {}
    n = 0
    for e in evs:
        todo = [m for k, m in ev[e].items() if k not in got]
        if not todo:
            continue
        with cf.ThreadPoolExecutor(6) as ex:
            for k, d in ex.map(tape, todo):
                got[k] = d
        n += 1
        if n % 20 == 0:
            wj(name, got)
            print(n, "events", len(got), "markets", sum(len(x["tr"]) for x in got.values()), "trades", round(time.time() - T0), "s", flush=True)
        if time.time() - T0 > float(mins) * 60:
            print("time is up")
            break
    wj(name, got)
    bad = [k for k, d in got.items() if ms[k]["vol"] > 0 and not d["tr"]]
    print("done", len(got), "of", sum(len(ev[e]) for e in evs), "| volume but no trades:", len(bad), bad[:10], "| not full:", sum(not d["full"] for d in got.values()))


def peek2():
    W = "https://en.wikipedia.org/w/api.php?format=json&formatversion=2&action=query&"
    for f in ("Superman 2025 film", "Avengers: Doomsday film", "Klara and the Sun film", "Mickey 17 film"):
        r = json.loads(web(W + "list=search&srlimit=3&srsearch=" + urllib.parse.quote(f)))
        if "query" not in r:
            print(json.dumps(r)[:600])
            continue
        t = [x["title"] for x in r["query"]["search"]]
        print("\nSEARCH", f, t)
        r = json.loads(web(W + "prop=revisions&rvprop=content|timestamp&rvslots=main&titles=" + urllib.parse.quote(t[0])))
        c = r["query"]["pages"][0]["revisions"][0]["slots"]["main"]["content"]
        for m in list_(re.finditer(r"otten.?[Tt]omatoes|rottentomatoes", c))[:12]:
            print("   ..", c[max(0, m.start() - 100):m.end() + 160].replace("\n", " "))
    b = web("https://web.archive.org/web/20250712232313id_/https://www.rottentomatoes.com/m/superman_2025")
    print("\nSNAP", len(b))
    for p in (r"reviewCount", r"critics-score", r"criticsScore", r"ratingCount", r"[Rr]eviews<", r"scorePercent"):
        for m in list_(re.finditer(p, b))[:5]:
            print(p, "..", b[max(0, m.start() - 200):m.end() + 200].replace("\n", " "))
    b = web("https://web.archive.org/cdx/search/cdx?url=rottentomatoes.com/m/superman_2025/reviews&matchType=prefix&output=json&fl=timestamp,original&from=20250708&to=20250715&limit=100")
    print("REV CDX", b[:3000])


CDX = "https://web.archive.org/cdx/search/cdx?output=json&fl=timestamp,original,statuscode,digest&filter=statuscode:200&limit=3000"
SLUG = {}          # hand fixes: event -> page path


def slugs(q, year, tv):
    """Likely page addresses for a film title, best guess first."""
    import unicodedata
    t = re.sub(r"\s*Rotten Tomatoes score\?$", "", q).strip()
    sea = re.search(r":? Season (\d+)", t)
    t0 = re.sub(r":? Season \d+", "", t)
    t0 = re.sub(r"\(.*?\)", "", t0)
    t0 = unicodedata.normalize("NFKD", t0).encode("ascii", "ignore").decode().lower().replace("&", "and").replace("'", "").replace(".", "")
    a = re.sub(r"[^a-z0-9]+", "_", t0).strip("_")
    if tv:
        n = int(sea.group(1)) if sea else 1
        return [f"tv/{a}/s{n:02d}", f"tv/{a}"]
    b = re.sub(r"^the_", "", a)
    out = []
    for x in (a, b):
        for y in (f"{x}_{year}", x, f"{x}_{year - 1}"):
            if "m/" + y not in out:
                out.append("m/" + y)
    return out


def parse(b):
    """(fresh, rotten, score, count) shown by an archived page."""
    for k in ("criticsAll", "criticsScore"):
        for m in re.finditer(r'"%s":\{([^{}]*)\}' % k, b):
            x = m.group(1)
            g = lambda n: (re.search(r'"%s":"?(\d+)' % n, x) or [None, None])[1]
            f, r, s, n = g("likedCount"), g("notLikedCount"), g("score"), g("reviewCount") or g("ratingCount")
            if s and (n or f):
                return [int(f) if f else None, int(r) if r else None, int(s), int(n) if n else None]
    m = re.search(r'"name":"Tomatometer"[^}]*?"ratingCount":(\d+)[^}]*?"ratingValue":"?(\d+)', b)
    if m:
        return [None, None, int(m.group(2)), int(m.group(1))]
    m = re.search(r'tomatometerscore="?(\d+)', b)
    n = re.search(r'(\d+)\+? (?:Critic )?Reviews', b)
    if m and n:
        return [None, None, int(m.group(1)), int(n.group(1))]
    return None


def st(t):
    return time.strftime("%Y%m%d%H%M%S", time.gmtime(t))


def uts(s):
    import calendar
    return calendar.timegm(time.strptime(s, "%Y%m%d%H%M%S"))


def way(mins="55", part="0", parts="1", days="10", step="2"):
    """Archived copies of each film's page in the last `days` days before the settle time -> review counts with honest times."""
    T0 = time.time()
    d = rj("markets")
    ev = {}
    for m in d["markets"].values():
        if m["res"] in ("yes", "no"):
            ev.setdefault(m["ev"], m)
    evs = sorted(ev, key=lambda e: -ev[e]["close"])
    evs = [e for i, e in enumerate(evs) if i % int(parts) == int(part)]
    name = f"way_{part}"
    got = rj(name, {}) or {}
    nf = 0
    for e in evs:
        if time.time() - T0 > float(mins) * 60:
            print("time is up")
            break
        m = ev[e]
        g = got.get(e)
        if g and g.get("done"):
            continue
        b = m["close"]
        a = b - float(days) * 86400
        yr = int(time.strftime("%Y", time.gmtime(b)))
        best = None
        for sl in ([SLUG[e]] if e in SLUG else slugs(m["q"], yr, "RTTV" in d["series"][m["s"]]["terms"])):
            try:
                r = json.loads(web(f"{CDX}&url=rottentomatoes.com/{sl}&from={st(a)}&to={st(b + 86400)}", tries=4, timeout=60) or "[]")[1:]
            except Exception as x:
                print("cdx fail", e, sl, str(x)[:80], flush=True)
                time.sleep(20)
                continue
            if r and (best is None or len(r) > len(best[1])):
                best = (sl, r)
            if len(r) >= 8:
                break
            time.sleep(1)
        if not best:
            got[e] = {"slug": None, "snaps": [], "done": 1}
            print(e, m["q"], "NO PAGE", flush=True)
            continue
        want, last = [], 0
        for t, u, _, dg in best[1]:
            if uts(t) - last >= float(step) * 3600 or uts(t) > b:
                want.append((t, u))
                last = uts(t)
        out, bad = [], 0

        def one(x):
            for i in range(4):
                try:
                    return x[0], parse(web(f"https://web.archive.org/web/{x[0]}id_/{x[1]}", tries=1, timeout=60))
                except Exception as err:
                    er = str(err)
                    if "404" in er or "403" in er:
                        return x[0], None
                    time.sleep(15 * (i + 1))
            return x[0], "fail"
        with cf.ThreadPoolExecutor(3) as ex:
            for t, p in ex.map(one, want):
                nf += 1
                if p and p != "fail":
                    out.append([uts(t)] + p)
                else:
                    bad += 1
        got[e] = {"slug": best[0], "snaps": out, "bad": bad, "n": len(best[1]), "done": 1}
        print(e, best[0], "copies", len(best[1]), "read", len(out), "bad", bad, "| last", out[-1][1:] if out else None, "settled", m["val"], f"| {nf} pages {time.time() - T0:.0f}s", flush=True)
        wj(name, got)
    wj(name, got)
    print("films", len(got), "with counts", sum(bool(g["snaps"]) for g in got.values()))


WAPI = "https://en.wikipedia.org/w/api.php?format=json&formatversion=2&maxlag=8&action=query&"


def wq(p):
    for i in range(6):
        time.sleep(1.0)
        r = json.loads(web(WAPI + urllib.parse.urlencode(p), tries=7, timeout=60))
        if "error" in r:
            time.sleep(5 * (i + 1))
            continue
        return r.get("query") or {}, (r.get("continue") or {})
    return {}, {}


def wparse(c):
    """[score, count] a film article states for Rotten Tomatoes."""
    m = re.search(r"\{\{\s*(?:Rotten Tomatoes prose|RT prose|Rotten Tomatoes)\s*\|([^{}]*)", c, re.I)
    if m:
        a = [x.strip() for x in m.group(1).split("|")]
        n = [x for x in a if re.fullmatch(r"\d+(\.\d+)?%?", x)]
        if len(n) >= 3 and "." not in n[0]:
            return [int(n[0].strip("%")), int(float(n[2]))]
    for m in re.finditer(r"[Rr]otten Tomatoes(\]\])?", c):
        x = re.sub(r"<ref[^>]*?/>|<ref.*?</ref>", " ", c[m.end():m.end() + 900], flags=re.S)[:420]
        x = re.sub(r"<!--.*?-->", " ", x, flags=re.S)
        s = re.search(r"(\d{1,3})\s?(?:%|percent)", x)
        n = re.search(r"(\d{1,3})(?:\]\])? (?:[\w\[\]|']+ ){0,3}?(?:critic|review)", x)
        if s and n and int(s.group(1)) <= 100:
            return [int(s.group(1)), int(n.group(1))]
    return None


def wiki(mins="55", days="12", step="2", part="", parts="1"):
    """Score + review count written in each film's Wikipedia article, by the time of the edit."""
    T0 = time.time()
    d = rj("markets")
    ev = {}
    for m in d["markets"].values():
        if m["res"] in ("yes", "no"):
            ev.setdefault(m["ev"], m)
    fn, old = "wiki" + part, rj("wiki", {}) or {}         # with a part: own file, films already in "wiki" are skipped
    got = rj(fn, {}) or {}
    for i, e in enumerate(sorted(ev, key=lambda e: -ev[e]["close"])):
        if part and (e in old or i % int(parts) != int(part)):
            continue
        if time.time() - T0 > float(mins) * 60:
            print("time is up")
            break
        if (got.get(e) or {}).get("done"):
            continue
        m = ev[e]
        b, tv = m["close"], "RTTV" in d["series"][m["s"]]["terms"]
        y = int(time.strftime("%Y", time.gmtime(b)))
        t = re.sub(r"\s*Rotten Tomatoes score\?$", "", m["q"]).strip().replace("Disney's ", "")
        t1 = re.sub(r"\s*\(.*?\)$", "", t)
        sea = re.search(r"^(.*?):? Season (\d+)", t)
        if tv:
            x, n = (sea.group(1), sea.group(2)) if sea else (t, "1")
            c = [f"{x} season {n}", x, f"{x} (TV series)", f"{x} ({y} TV series)", f"{x} (miniseries)"]
        else:
            c = [f"{t1} ({y} film)", f"{t1} ({y - 1} film)", f"{t1} (film)", t1, t]
        q, _ = wq({"prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(c[:5]), "redirects": 1})
        pg = {p["title"]: p["revisions"][0]["slots"]["main"].get("content") or "" for p in q.get("pages") or [] if p.get("revisions")}
        red = {r["from"]: r["to"] for r in (q.get("redirects") or []) + (q.get("normalized") or [])}
        pick = None
        for x in c:
            x = red.get(red.get(x, x), red.get(x, x))
            if x in pg and re.search("rotten.?tomatoes", pg[x], re.I):
                pick = x
                break
        if not pick:
            got[e] = {"title": None, "snaps": [], "done": 1}
            print(e, t, "NO ARTICLE", [*pg], flush=True)
            continue
        sl = re.search(r"rottentomatoes\.com/(m/[a-z0-9_-]+|tv/[a-z0-9_/-]+)", pg[pick]) or re.search(r"Rotten Tomatoes[^}]*?\|\s*(?:id\s*=\s*)?((?:m/)?[a-z0-9]+(?:_[a-z0-9]+)+)", pg[pick])
        revs, cont = [], {}
        while True:
            p = {"prop": "revisions", "rvprop": "ids|timestamp", "rvlimit": 500, "titles": pick, "rvstart": st(b + 86400), "rvend": st(b - float(days) * 86400), "rvdir": "older"}
            p.update({k: v for k, v in cont.items() if k != "continue"})
            q, cont = wq(p)
            for pp in q.get("pages") or []:
                revs += [(int(yesno.iso_ts(r["timestamp"])), r["revid"]) for r in pp.get("revisions") or []]
            if not cont or len(revs) > 6000:
                break
        revs.sort()
        want, last = [], None         # the last edit of every `step`-hour block
        for i, (t2, rid) in enumerate(revs):
            if i + 1 == len(revs) or int(revs[i + 1][0] // (float(step) * 3600)) != int(t2 // (float(step) * 3600)):
                want.append((t2, rid))
        out = []
        for i in range(0, len(want), 5):
            q, _ = wq({"prop": "revisions", "rvprop": "ids|timestamp|content", "rvslots": "main", "revids": "|".join(str(r) for _, r in want[i:i + 5])})
            for pp in q.get("pages") or []:
                for r in pp.get("revisions") or []:
                    x = wparse(r["slots"]["main"].get("content") or "")
                    if x:
                        out.append([int(yesno.iso_ts(r["timestamp"]))] + x)
        out.sort()
        got[e] = {"title": pick, "slug": sl.group(1) if sl else None, "snaps": out, "edits": len(revs), "asked": len(want), "done": 1}
        print(e, "|", pick, "|", got[e]["slug"], "| edits", len(revs), "read", len(want), "with a score", len(out), "| last", out[-1][1:] if out else None, "settled", m["val"], f"| {time.time() - T0:.0f}s", flush=True)
        wj(fn, got)
    wj(fn, got)
    print("films", len(got), "with counts", sum(bool(g["snaps"]) for g in got.values()))


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
