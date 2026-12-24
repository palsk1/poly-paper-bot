#!/usr/bin/env python3
"""Soccer during the game (gap hunt, idea 6, 24 Dec 2026). Network parts run in GitHub Actions:
  probe gap_soccer_peek            what the free sources look like
"""
import collections, gzip, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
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
    """Every finished game of a league between two unix days (10-day ranges)."""
    out, t, bad = {}, a, None
    while t < b:
        u = min(t + 9 * 86400, b)
        st, j = get(f"{E}/{slug}/scoreboard", {"dates": time.strftime("%Y%m%d", time.gmtime(t)) + "-" + time.strftime("%Y%m%d", time.gmtime(u))})
        if st != 200:
            bad = f"{st} {sh(j, 80)}"
            if st in (400, 403, 404):
                break
        else:
            for e in j.get("events") or []:
                c = (e.get("competitions") or [{}])[0]
                ty = ((c.get("status") or e.get("status") or {}).get("type") or {})
                x = {q.get("homeAway"): q for q in c.get("competitors") or []}
                if "home" in x and "away" in x:
                    f = lambda q: [q["team"].get("displayName"), q["team"].get("shortDisplayName"), q["team"].get("abbreviation"), q.get("score")]
                    out[e["id"]] = {"d": e.get("date"), "h": f(x["home"]), "a": f(x["away"]), "hid": x["home"]["team"].get("id"), "st": ty.get("name")}
        t = u + 86400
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


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
