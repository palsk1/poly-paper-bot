#!/usr/bin/env python3
"""Soccer during the game (gap hunt, idea 6, 24 Dec 2026). Network parts run in GitHub Actions:
  probe gap_soccer_peek            what the free sources look like
"""
import calendar, collections, gzip, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, zlib
from concurrent.futures import ThreadPoolExecutor
import bot, yesno

DIR = "bt_cache/gap_soccer"
T0 = time.time()
E = "https://site.api.espn.com/apis/site/v2/sports/soccer"
G = "https://gamma-api.polymarket.com"
its = lambda s: yesno.iso_ts(s) if s else None


def rj(p, d=None):
    try:
        with gzip.open(os.path.join(DIR, p), "rt") as f:
            return json.load(f)
    except Exception:
        return d


def wj(p, o):
    os.makedirs(DIR, exist_ok=True)
    q = os.path.join(DIR, p)
    with gzip.open(q + ".tmp", "wt") as f:
        json.dump(o, f, separators=(",", ":"))
    os.replace(q + ".tmp", q)


def sh(x, n=1500):
    return (x if isinstance(x, str) else json.dumps(x, separators=(",", ":")))[:n]


UA = "research-script/1.0"        # honest generic name; if a site refuses it we use another source


def get(url, params=None):
    """One plain request with an honest name -> (status, json or text)."""
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=30) as r:
            t = r.read().decode("utf-8", "replace")
            try:
                return r.status, json.loads(t)
            except ValueError:
                return r.status, t
    except urllib.error.HTTPError as e:
        b = e.read()
        try:
            b = gzip.decompress(b)
        except Exception:
            pass
        return e.code, b[:300].decode("utf-8", "replace")
    except Exception as e:
        return 0, str(e)[:200]


def peek():
    print("== espn, one league, honest name")
    st, j = get(f"{E}/eng.1/scoreboard", {"dates": "20261219"})
    print(st, sh(j, 1500))
    if st == 200 and j.get("events"):
        st, s = get(f"{E}/eng.1/summary", {"event": j["events"][0]["id"]})
        print(st, sh([k for k in (s.get("keyEvents") or [])][:6], 3000) if st == 200 else sh(s))
    print("== kalshi live data for soccer (milestones)")
    r = yesno.kget("/markets", {"series_ticker": "KXEPLGAME", "status": "settled", "limit": 3})
    ev = (r.get("markets") or [{}])[0].get("event_ticker")
    for p in ({"related_event_ticker": ev, "limit": 5},):
        try:
            m = yesno.kget("/milestones", p).get("milestones") or []
            print(ev, sh(m, 1800))
            for x in m[:2]:
                for path in (f"/live_data/{x.get('type')}/milestone/{x['id']}", f"/live_data/milestone/{x['id']}", f"/live_data/{x.get('type')}/milestone/{x['id']}/game_stats", f"/live_data/milestone/{x['id']}/game_stats"):
                    try:
                        print("  ", path, sh(yesno.kget(path, {}), 4000))
                    except Exception as e:
                        print("  ", path, str(e)[:120])
        except Exception as e:
            print("  milestones", str(e)[:200])
    print("== kalshi series")
    r = yesno.kget("/series", {})
    for s in r.get("series") or []:
        t = s["ticker"]
        if re.search(r"^KX(EPL|MLS|UCL|EFLCHAMP|LIGUE1|LALIGA|SERIEA|EREDIV|WC)", t):
            print("  ", t, s.get("title"), s.get("fee_type"), s.get("fee_multiplier"))
    print("== kalshi milestones / live data")
    for tk in ("KXEPLGAME", "KXEPLTOTAL", "KXEPLBTTS"):
        r = yesno.kget("/markets", {"series_ticker": tk, "status": "settled", "limit": 3})
        print(tk, sh(r.get("markets") or [], 2500))
    print("== polymarket")
    j = bot.http_json(f"{G}/events/keyset", {"tag_id": 100350, "closed": "true", "limit": 5, "order": "startTime", "ascending": "false"})
    evs = bot.envelope_rows(j, "events", "data")
    for e in evs[:5]:
        print("  ", e.get("slug"), e.get("title"), e.get("startTime"), e.get("endDate"), len(e.get("markets") or []))
    if evs:
        print(sh(evs[0], 5000))



LG = dict(x.split("=") for x in """EPL=eng.1 EFLCHAMPIONSHIP=eng.2 EFLL1=eng.3 EFLL2=eng.4 ENGNL=eng.5 FACUP=eng.fa EFLCUP=eng.league_cup LALIGA=esp.1
LALIGA2=esp.2 COPADELREY=esp.copa_del_rey SERIEA=ita.1 SERIEB=ita.2 COPPAITALIA=ita.coppa_italia BUNDESLIGA=ger.1 BUNDESLIGA2=ger.2
DFBPOKAL=ger.dfb_pokal LIGUE1=fra.1 LIGUE2=fra.2 COUPEDEFRANCE=fra.coupe_de_france MLS=usa.1 USL=usa.usl.1 NWSL=usa.nwsl
LEAGUESCUP=concacaf.leagues.cup UCL=uefa.champions UEL=uefa.europa UECL=uefa.europa.conf UCLW=uefa.wchampions UEFANL=uefa.nations
ARGPREMDIV=arg.1 ARGNACB=arg.2 BRASILEIRO=bra.1 BRASILEIROB=bra.2 COPADOBRASIL=bra.copa_do_brazil DIMAYOR=col.1 SAUDIPL=ksa.1
LIGAMX=mex.1 LIGAEXP=mex.2 EREDIVISIE=ned.1 EERSTEDIV=ned.2 KNVBCUP=ned.cup LIGAPORTUGAL=por.1 TACAPORT=por.taca.portugal
BELGIANPL=bel.1 SUPERLIG=tur.1 ECULP=ecu.1 URYPD=uru.1 PERLIGA1=per.1 VENFUTVE=ven.1 BOLPDIV=bol.1 APFDDH=par.1 CHLLDP=chi.1
SCOTTISHPREM=sco.1 CHNSL=chn.1 JLEAGUE=jpn.1 ALLSVENSKAN=swe.1 ELITESERIEN=nor.1 DENSUPERLIGA=den.1 SLGREECE=gre.1 SWISSLEAGUE=sui.1
ALEAGUE=aus.1 THAIL1=tha.1 IDNSL=idn.1 INDSL=ind.1 AUTBUNDES=aut.1 ROML1=rou.1 WC=fifa.world INTLFRIENDLY=fifa.friendly
AFCON=caf.nations CONMEBOLLIB=conmebol.libertadores CONMEBOLSUD=conmebol.sudamericana AFCCL=afc.champions ISRPL=isr.1 EWSL=eng.w.1
CONCACAFNL=concacaf.nations.league CLUBF=club.friendly EKSTRAKLASA=pol.1 KLEAGUE=kor.1 USLCUP=usa.usl.l1.cup SAPSL=rsa.1 CZEFL=cze.1""".split())


def days(a, b):
    t = a
    while t <= b:
        yield time.strftime("%Y%m%d", time.gmtime(t))
        t += 86400


def espn_list(slug, a, b):
    """Every finished game of a league between two unix days (month by month)."""
    out, bad = {}, None
    for mo in sorted({d[:6] for d in days(a, b)}):
        st, j = get(f"{E}/{slug}/scoreboard", {"dates": mo, "limit": 400})
        if st == 400:
            st, j = get(f"{E}/{slug}/scoreboard", {"dates": mo})
        if st != 200:
            bad = f"{st} {sh(j, 80)}"
            if st == 403:
                break
        else:
            for e in j.get("events") or []:
                c = (e.get("competitions") or [{}])[0]
                ty = ((c.get("status") or e.get("status") or {}).get("type") or {})
                x = {q.get("homeAway"): q for q in c.get("competitors") or []}
                if "home" in x and "away" in x:
                    f = lambda q: [q["team"].get("displayName"), q["team"].get("shortDisplayName"), q["team"].get("abbreviation"), q.get("score")]
                    out[e["id"]] = {"d": e.get("date"), "h": f(x["home"]), "a": f(x["away"]), "hid": x["home"]["team"].get("id"), "st": ty.get("name")}
    return out, bad


def tst():
    for q in ({"dates": "20261201-20261210"}, {"dates": "20261201-20261210", "limit": 200}, {"dates": "202611"}, {"dates": "20261205", "limit": 100}):
        for slug in ("eng.1", "swe.1"):
            st, j = get(f"{E}/{slug}/scoreboard", q)
            print(slug, q, st, len(j.get("events") or []) if st == 200 else sh(j, 200))


def espn_sum(slug, gid):
    for i in range(3):
        st, s = get(f"{E}/{slug}/summary", {"event": gid})
        if st == 200:
            break
        if st in (403, 404):
            return None
        time.sleep(2 + 4 * i)
    else:
        return None
    ev = []
    for k in s.get("keyEvents") or []:
        ty = (k.get("type") or {}).get("type") or (k.get("type") or {}).get("text")
        if k.get("scoringPlay") or re.search(r"kick|half|end|start|red|goal|pen|var|regulation|time", str(ty), re.I):
            ev.append([ty, (k.get("period") or {}).get("number"), (k.get("clock") or {}).get("displayValue"), its(k.get("wallclock")),
                       (k.get("team") or {}).get("id"), 1 if k.get("scoringPlay") else 0])
    return ev


def espn(sub="", since="20250801"):
    """Goal times with wall clock for every league in LG (or a comma list): espn_<series>.json.gz"""
    a, b = its(f"{since[:4]}-{since[4:6]}-{since[6:]}T00:00:00Z"), int(time.time()) - 86400
    for ser, slug in LG.items():
        if sub and sub != "all" and ser not in sub.split(","):
            continue
        p = f"espn_{ser}.json.gz"
        have = rj(p, {})
        got, bad = espn_list(slug, a, b)
        for g, v in got.items():
            if "ev" not in have.get(g, {}):
                have[g] = v
        todo = [g for g, v in have.items() if "ev" not in v and str(v["st"]) in ("STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_AET", "STATUS_FINAL_PEN")]
        tst = [x for x in (espn_sum(slug, g) for g in todo[-4:]) if x]
        w = sum(1 for x in tst if any(k[3] for k in x))
        print(f"{ser} {slug}: {len(got)} games, to read {len(todo)}, wall clock in {w} of {len(todo[-4:])} tests, err {bad} ({time.time() - T0:.0f}s)", flush=True)
        if w and since != "20261101":
            with ThreadPoolExecutor(8) as ex:
                for g, x in zip(todo, ex.map(lambda g: espn_sum(slug, g), todo)):
                    if x is not None:
                        have[g]["ev"] = x
        if tst:
            print("    ", sh([k for k in tst[-1]], 500), flush=True)
        if have:
            wj(p, have)



# ---------------------------------------------------------------- Kalshi
def norm(x):
    import unicodedata
    x = unicodedata.normalize("NFKD", str(x or "")).encode("ascii", "ignore").decode().lower().replace("&", " and ")
    return [w for w in re.split(r"[^a-z0-9]+", x) if w and w not in ("fc", "cf", "sc", "afc", "ac", "the", "club", "de", "cd", "if", "bk", "fk", "sk", "ca")]


def nsim(k, e):
    """How alike are a Kalshi team name and an ESPN team [long, short, code]? 0..1"""
    best = 0.0
    a = norm(k)
    for nm in e[:2]:
        b = norm(nm)
        if not a or not b:
            continue
        hit = sum(max((1.0 if x == y else 0.8 if len(x) > 2 and len(y) > 2 and (x.startswith(y) or y.startswith(x)) else 0.0) for y in b) for x in a)
        best = max(best, hit / min(len(a), len(b)) * (0.9 if len(a) != len(b) else 1.0))
    return min(best, 1.0)


def klist(ser):
    """Every settled market of one Kalshi series (no volume filter), both lists."""
    out = {}
    for path in ("/markets", "/historical/markets"):
        cur = None
        for _ in range(400):
            q = {"series_ticker": ser, "limit": 1000}
            if path == "/markets":
                q["status"] = "settled"
            if cur:
                q["cursor"] = cur
            try:
                r = yesno.kget(path, q)
            except Exception as e:
                print("  list failed", ser, path, str(e)[:100], flush=True)
                break
            for m in r.get("markets") or []:
                tk = m.get("ticker") or ""
                if tk.startswith(ser + "-"):
                    out.setdefault(tk, {"t": tk, "ev": m.get("event_ticker"), "n": m.get("yes_sub_title"), "res": m.get("result"),
                                        "open": its(m.get("open_time")), "close": its(m.get("close_time")), "k": m.get("floor_strike"),
                                        "v": bot.fnum(m.get("volume_fp") or m.get("volume"), 0), "old": path[1] == "h"})
            cur = r.get("cursor")
            if not cur or not r.get("markets"):
                break
    return out


MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def evday(ev):
    m = re.match(r"(\d\d)([A-Z]{3})(\d\d)", ev.split("-")[1])
    return calendar.timegm((2000 + int(m[1]), MON[m[2]], int(m[3]), 12, 0, 0)) if m and m[2] in MON else 0


def match_k(mk, es):
    """{kalshi game code (after the dash): (espn id, home ticker suffix, away ticker suffix, score)}"""
    evs = collections.defaultdict(list)
    for m in mk.values():
        evs[m["ev"]].append(m)
    byd = collections.defaultdict(list)
    for gid, g in es.items():
        t = its(g["d"])
        if t:
            byd[t // 86400].append((gid, g))
    out = {}
    for ev, ms in evs.items():
        s = [m for m in ms if not m["t"].endswith("-TIE")]
        if len(s) != 2 or len(ms) != 3:
            continue
        d, best = evday(ev), None
        for dd in (-1, 0, 1):
            for gid, g in byd.get(d // 86400 + dd, []):
                for x, y in ((s[0], s[1]), (s[1], s[0])):
                    sc = nsim(x["n"], g["h"]) + nsim(y["n"], g["a"]) - 0.02 * abs(dd)
                    if min(nsim(x["n"], g["h"]), nsim(y["n"], g["a"])) < 0.3:
                        sc -= 0.6
                    if best is None or sc > best[0]:
                        best = (sc, gid, x["t"].rsplit("-", 1)[1], y["t"].rsplit("-", 1)[1])
        if best and best[0] >= 1.1:
            out[ev.split("-", 1)[1]] = (best[1], best[2], best[3], round(best[0], 2))
    n = collections.Counter(v[0] for v in out.values())
    return {k: v for k, v in out.items() if n[v[0]] == 1}


def crow(c):
    def px(b, k):
        d = c.get(b) or {}
        v = d.get(k + "_dollars")
        if v in (None, ""):
            v = d.get(k)                 # /historical names them close / low / high, in dollars as text
        return None if v in (None, "") else round(float(v) * 100, 1)
    # end of minute, bid close/low/high, ask close/low/high, contracts, trade low/high
    return [int(c.get("end_period_ts") or 0), px("yes_bid", "close"), px("yes_bid", "low"), px("yes_bid", "high"), px("yes_ask", "close"),
            px("yes_ask", "low"), px("yes_ask", "high"), round(bot.fnum(c.get("volume_fp") or c.get("volume"), 0)), px("price", "low"), px("price", "high")]


def cand(m, a, b):
    ser = m["ev"].split("-")[0]
    ps = [f"/historical/markets/{m['t']}/candlesticks", f"/series/{ser}/markets/{m['t']}/candlesticks"]
    for path in ps if m["old"] else ps[::-1]:
        try:
            r = yesno.kget(path, {"start_ts": a, "end_ts": b, "period_interval": 1})
        except Exception:
            continue
        rows = [crow(c) for c in r.get("candlesticks") or []]
        if rows:
            return rows
    return None


def kal(what="GAME", sub="all", mins="60"):
    """1-minute Kalshi candles from 20 min before to 150 min after kick-off for every ESPN-matched game."""
    lim = float(mins) * 60
    for i, ser in enumerate(LG):
        if sub in ("p0", "p1") and i % 2 != int(sub[1]) or sub not in ("all", "p0", "p1") and ser not in sub.split(","):
            continue
        es = {g: v for g, v in rj(f"espn_{ser}.json.gz", {}).items() if "ev" in v}      # an empty list = a goalless game: keep it
        if not es or time.time() - T0 > lim:
            continue
        gm = rj(f"mk_{ser}_GAME.json.gz") or klist(f"KX{ser}GAME")
        wj(f"mk_{ser}_GAME.json.gz", gm)
        mt = match_k(gm, es)
        mk = gm if what == "GAME" else rj(f"mk_{ser}_{what}.json.gz") or klist(f"KX{ser}{what}")
        if what != "GAME":
            wj(f"mk_{ser}_{what}.json.gz", mk)
        nev = len({m["ev"] for m in gm.values()})
        p = f"cd_{ser}_{what}.json.gz"
        cs = rj(p, {})
        jobs = []
        for m in mk.values():
            c = m["ev"].split("-", 1)[1]
            if c in mt and m["t"] not in cs:
                ko = its(es[mt[c][0]]["d"])
                jobs.append((m, ko - 1200, ko + 9000))
        print(f"{ser}: ESPN {len(es)}, Kalshi games {nev}, matched {len(mt)}, markets to read {len(jobs)} ({time.time() - T0:.0f}s)", flush=True)
        bad = 0
        with ThreadPoolExecutor(7) as ex:
            for i in range(0, len(jobs), 300):
                if time.time() - T0 > lim:
                    print("  out of time, run again", flush=True)
                    break
                for (m, a, b), r in zip(jobs[i:i + 300], ex.map(lambda j: cand(*j), jobs[i:i + 300])):
                    if r is None:
                        bad += 1
                    else:
                        cs[m["t"]] = r
        wj(p, cs)
        wj(f"mt_{ser}.json.gz", mt)
        print(f"   have {len(cs)}, empty {bad} ({time.time() - T0:.0f}s)", flush=True)



# ---------------------------------------------------------------- Polymarket
def jl(x):
    return json.loads(x) if isinstance(x, str) else (x or [])


def pmrow(e):
    """A plain match event (home / draw / away) -> one small row, whatever its volume."""
    ms = e.get("markets") or []
    dr = [m for m in ms if re.search(r"draw", str(m.get("groupItemTitle") or m.get("question")), re.I)]
    if len(ms) != 3 or len(dr) != 1 or not re.search(r"\d{4}-\d\d-\d\d$", str(e.get("slug"))):
        return None
    r = {"slug": e["slug"], "title": e.get("title"), "start": e.get("startTime") or e.get("endDate"), "made": e.get("createdAt"), "v": e.get("volume"), "m": []}
    for m in ms:
        r["m"].append({"c": m.get("conditionId"), "g": m.get("groupItemTitle"), "o": jl(m.get("outcomes")), "p": jl(m.get("outcomePrices")), "tk": jl(m.get("clobTokenIds")),
                       "v": bot.fnum(m.get("volumeNum") or m.get("volume"), 0), "fee": (m.get("feeSchedule") or {}).get("rate"), "ct": m.get("closedTime"), "d": m is dr[0],
                       "gs": m.get("gameStartTime"), "acc": m.get("acceptingOrdersTimestamp")})
    return r


def pmlist(a="202509", b="202612"):
    """Every soccer match event on Polymarket, closed, by end date (no volume filter): pm_<yyyymm>.json.gz"""
    wins = []
    for mo in sorted({d[:6] for d in days(its(f"{a[:4]}-{a[4:]}-01T00:00:00Z"), its(f"{b[:4]}-{b[4:]}-28T00:00:00Z"))}):
        t0 = its(f"{mo[:4]}-{mo[4:]}-01T00:00:00Z")
        t1 = min(its(f"{int(mo[:4]) + (mo[4:] == '12')}-{int(mo[4:]) % 12 + 1:02d}-01T00:00:00Z"), int(time.time()) - 86400)
        if not rj(f"pm_{mo}.json.gz"):
            wins += [(mo, t, min(t + 86400, t1)) for t in range(t0, t1, 86400)]

    def one(w):
        out, cur, n = {}, None, 0
        f = lambda t: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))
        for _ in range(80):
            q = {"tag_id": 100350, "closed": "true", "limit": 50, "end_date_min": f(w[1]), "end_date_max": f(w[2])}
            if cur:
                q["after_cursor"] = cur
            try:
                r = bot.http_json(f"{G}/events/keyset", q)
            except Exception as e:
                print("  gamma failed", f(w[1]), str(e)[:120], flush=True)
                return w, None, n
            ev = bot.envelope_rows(r, "events", "data")
            n += len(ev)
            for e in ev:
                x = pmrow(e)
                if x:
                    out[x["slug"]] = x
            cur = r.get("next_cursor") if isinstance(r, dict) else None
            if not ev or not cur:
                break
        return w, out, n
    acc, cnt, bad = collections.defaultdict(dict), collections.Counter(), collections.Counter()
    with ThreadPoolExecutor(6) as ex:
        for w, o, n in ex.map(one, wins):
            cnt[w[0]] += n
            if o is None:
                bad[w[0]] += 1
            else:
                acc[w[0]].update(o)
    for mo, o in sorted(acc.items()):
        print(mo, "events read", cnt[mo], "matches", len(o), "failed days", bad[mo], f"({time.time() - T0:.0f}s)", flush=True)
        if not bad[mo]:
            wj(f"pm_{mo}.json.gz", o)


def pmtest():
    r = bot.http_json(f"{G}/events/keyset", {"tag_id": 100350, "closed": "true", "limit": 50, "end_date_min": "2026-05-09T00:00:00Z", "end_date_max": "2026-05-10T00:00:00Z"})
    ev = [x for x in map(pmrow, bot.envelope_rows(r, "events", "data")) if x]
    print(len(ev), sh(ev[:1], 1500))
    if not ev:
        return
    x = ev[0]
    ko = its(x["start"])
    tk = [m for m in x["m"] if m["d"]][0]["tk"][0]
    D = "https://data-api.polymarket.com"
    for q in ({"start_ts": ko - 90000, "end_ts": ko + 9000, "fidelity": 1}, {"startTs": ko - 90000, "endTs": ko + 9000, "fidelity": 1}, {"start": ko - 3600, "end": ko + 9000, "fidelity": 1}, {"interval": "max", "fidelity": 1}, {"interval": "max"}):
        st, j = get(f"{D}/v2/prices-history", {"token_id": tk, **q})
        h = bot.envelope_rows(j, "history", "data") if st == 200 else []
        print(q, st, len(h), sh(h[:2]), sh(h[-1:]) if h else sh(j, 200))


def fees():
    """Waiting-order fee of every winner series."""
    for s in yesno.kget("/series", {}).get("series") or []:
        m = re.match(r"^KX(.+)GAME$", s["ticker"])
        if m and m[1] in LG:
            print(m[1], s.get("fee_type"), s.get("fee_multiplier"))


def tapes(part="p0", mins="100", n="0"):
    """Whole trade lists from the first minute (20+ minutes into the second half) a side is at 83-98c until 2 minutes after the
    final whistle, every game: tr_<part>_<k>.json.gz = {ticker: {a, b, tr: [[unix, yes price in 0.1c, contracts, 1 = hurried side bought Yes]]}}"""
    os.makedirs("/tmp/soccer", exist_ok=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import soccer_look as L, late as LT
    fees()
    L.build()
    want = []
    for g in L.load(sealed=True):
        if zlib.crc32(g["code"].encode()) % 2 != int(part[1]):
            continue
        for s in "hda":
            for r in g["m"][s][2]:
                if g["s2"] + 1200 <= r[0] <= g["end"] and r[1] is not None and r[4] is not None and (83 <= r[1] < 98 or 83 <= 100 - r[4] < 98):
                    want.append((g["m"][s][0], r[0], g["end"] + 120))
                    break
    want.sort()
    if int(n):
        want = want[::max(1, len(want) // int(n))]
    print(part, "markets", len(want), flush=True)
    bad = tot = 0
    for i in range(0, len(want), 400):
        fn = f"tr_{part}_{i // 400:03d}.json.gz" if not int(n) else "trtest.json.gz"
        have = rj(fn, {})
        todo = [w for w in want[i:i + 400] if w[0] not in have]
        with ThreadPoolExecutor(7) as ex:
            for w, tr in zip(todo, ex.map(lambda w: LT.tape(*w), todo)):
                if tr is None:
                    bad += 1
                    continue
                m = []
                for x in tr:
                    x = [int(x[0]), x[1], x[2], x[3]]
                    if m and m[-1][0] == x[0] and m[-1][1] == x[1] and m[-1][3] == x[3]:
                        m[-1][2] = round(m[-1][2] + x[2], 2)
                    else:
                        m.append(x)
                have[w[0]] = {"a": w[1], "b": w[2], "tr": m}
                tot += len(tr)
        wj(fn, have)
        print(f"  {i + 400} trades {tot:,} bad {bad} empty {sum(1 for v in have.values() if not v['tr'])} ({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > float(mins) * 60:
            print("  out of time, run again")
            break


def draws(mins="60"):
    """Control: hourly prices of every draw market 30 to 18 hours before the planned kick-off, no volume filter: dr.json.gz"""
    have, jobs = rj("dr.json.gz", {}), []
    for ser in LG:
        es, mt, mk = (rj(f"{a}_{ser}{b}.json.gz", {}) for a, b in (("espn", ""), ("mt", ""), ("mk", "_GAME")))
        for code, (gid, *_) in mt.items():
            m = mk.get(f"KX{ser}GAME-{code}-TIE")
            ko = its((es.get(gid) or {}).get("d"))
            if m and ko and m["t"] not in have:
                jobs.append((m, ko, ser))
    print("draw markets", len(jobs), flush=True)

    def one(j):
        m, ko, ser = j
        for path in (f"/historical/markets/{m['t']}/candlesticks", f"/series/KX{ser}GAME/markets/{m['t']}/candlesticks")[::1 if m["old"] else -1]:
            try:
                r = yesno.kget(path, {"start_ts": ko - 30 * 3600, "end_ts": ko - 18 * 3600, "period_interval": 60})
            except Exception:
                continue
            if r.get("candlesticks"):
                return [crow(c) for c in r["candlesticks"]]
        return []
    for i in range(0, len(jobs), 1000):
        with ThreadPoolExecutor(6) as ex:
            for j, r in zip(jobs[i:i + 1000], ex.map(one, jobs[i:i + 1000])):
                have[j[0]["t"]] = {"ko": j[1], "res": j[0]["res"], "open": j[0]["open"], "lg": j[2], "v": j[0]["v"], "c": r}
        wj("dr.json.gz", have)
        print(i + 1000, "empty", sum(1 for v in have.values() if not v["c"]), f"({time.time() - T0:.0f}s)", flush=True)
        if time.time() - T0 > float(mins) * 60:
            break


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
