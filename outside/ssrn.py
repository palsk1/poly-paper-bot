#!/usr/bin/env python3
"""Trading papers from SSRN, replayed on old prices and on a $300 bank (27 Dec 2026). Research only, paper only.

    git clone --depth 1 https://github.com/pst-group/pysystemtrade PST      # futures prices to Mar 2024 (public)
    git clone --depth 1 https://github.com/fxhhfx/tsmom-etf-paper ETF       # fund prices 2002 to Oct 2026 (public)
    python3 store.py pull bt_cache/out_ssrn                                 # AQR's own momentum file
    pip install pandas numpy openpyxl
    python3 outside/ssrn.py run PST ETF        # all 13 rules, both cost levels, exam, tables
    python3 outside/ssrn.py selftest           # offline checks on made-up prices
    (probe out_ssrn_fetch refreshes AQR's file; AQR's site is blocked from Claude's workspace)

Rules written down first: backtest/ssrn_prereg.md. Report: backtest/ssrn.md.
To add a rule: write a function returning a table of positions (one row a month-end, one column a market, 1.0 = a bet as
big as the bank) and add it to rules().
"""
import os
import sys
import urllib.request

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
DATA = os.path.join(ROOT, "bt_cache", "out_ssrn")
AQR = "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx"
BANK, RISK, MAX_BETS, YEAR = 300.0, 0.15, 5.0, 252

FAM = {
    "cmd": "CRUDE_W BRENT_W HEATOIL GASOILINE GASOIL GAS_US GOLD SILVER COPPER PLAT PALLAD CORN WHEAT REDWHEAT SOYBEAN "
           "SOYMEAL SOYOIL COCOA COFFEE COTTON2 SUGAR11 OJ LIVECOW LEANHOG FEEDCOW RICE".split(),
    "fx": "AUD CAD CHF EUR GBP JPY NZD NOK SEK MXP".split(),
    "idx": "SP500 NASDAQ DOW RUSSELL DAX CAC AEX EUROSTX FTSE100 IBEX NIKKEI HANG OMX MSCISING KOSPI".split(),
    "bond": "US2 US5 US10 US20 BUND BOBL GILT JGB CAD10 BTP".split(),
}
MAIN = ["cmd", "fx", "idx"]
OF = {m: f for f, ms in FAM.items() for m in ms}
CHEAP = {"GOLD", "SILVER"}


def side_cost(m):          # one way, share of the bet
    return {"fx": .0001, "idx": .0002, "cmd": .0010, "bond": .0002}[OF[m]] if m != "GOLD" else .0003


def hold_cost(m):          # a year, share of the bet
    return .008 if OF[m] == "fx" or m in CHEAP else .03


# ------------------------------------------------------------------ prices
def last_of_day(df):
    df.index = pd.to_datetime(df.index)
    df = df[~df.index.duplicated(keep="last")].sort_index()
    return df.groupby(df.index.normalize()).last()


def load_futures(pst):
    """daily returns, plain prices, carry a year and the near-minus-far return, one column a market"""
    ret, px, car = {}, {}, {}
    near_far = {}
    for m in OF:
        a = last_of_day(pd.read_csv(f"{pst}/data/futures/adjusted_prices_csv/{m}.csv", index_col=0)).iloc[:, 0].dropna()
        M = last_of_day(pd.read_csv(f"{pst}/data/futures/multiple_prices_csv/{m}.csv", index_col=0))
        p = M["PRICE"].reindex(a.index).ffill()
        base = p.shift(1).where(p.shift(1) > 0)
        ret[m] = (a.diff() / base).where(lambda r: r.abs() < 0.6)
        px[m] = p
        pc, cc = (pd.to_numeric(M[c], errors="coerce") for c in ("PRICE_CONTRACT", "CARRY_CONTRACT"))
        gap = ((cc // 10000 - pc // 10000) + ((cc // 100 % 100) - (pc // 100 % 100)) / 12).replace(0, np.nan)
        # paid for waiting: the nearer month dearer than the later one = you earn it by holding
        car[m] = ((M["PRICE"] - M["CARRY"]) / M["PRICE"].abs() / gap).reindex(a.index)
        rp = (M["PRICE"].diff() / M["PRICE"].shift(1)).where(pc == pc.shift(1))
        rc = (M["CARRY"].diff() / M["CARRY"].shift(1)).where(cc == cc.shift(1))
        near_far[m] = ((rp - rc) * np.sign(gap)).reindex(a.index)
    f = lambda d: pd.DataFrame(d).sort_index()
    R = f(ret)
    R = R[R.index.dayofweek < 5]
    return R, f(px).reindex(R.index).ffill(limit=5), f(car).reindex(R.index).ffill(limit=10), f(near_far).reindex(R.index)


# ------------------------------------------------------------------ building blocks (all known at the month's last close)
def month_ends(R):
    s = pd.Series(R.index, index=R.index)
    return pd.DatetimeIndex(s.groupby([R.index.year, R.index.month]).last())


def ann_vol(R):
    v = np.sqrt((R ** 2).ewm(com=60, min_periods=60, ignore_na=True).mean() * YEAR)
    return v.where(v > .005)


def past(R, months, skip=0):
    """return over the last `months` months, skipping the newest `skip`; needs enough real days"""
    n, k = int(months * 21), int(skip * 21)
    L = np.log1p(R.clip(lower=-.95))
    S = L.fillna(0).rolling(n - k).sum().shift(k)
    return S.where(R.notna().rolling(n - k).sum().shift(k) > .8 * (n - k)).where(R.notna().rolling(10).sum() > 0)


def trend(R, V, months, long_only=False):
    parts = []
    for m in months:
        s = np.sign(past(R, m))
        parts.append(s.clip(lower=0) if long_only else s)
    sig = sum(parts) / len(parts)
    w = sig * .40 / V
    return w.div(w.notna().sum(axis=1).replace(0, np.nan), axis=0)


def ranked(score, V, fams, least=5):
    """inside each family: up on the high ranks, down on the low ranks, weights by rank, equal bumpiness a market"""
    out = []
    for f in fams:
        s = score[[c for c in FAM[f] if c in score]]
        n = s.notna().sum(axis=1)
        r = s.rank(axis=1).sub((n + 1) / 2, axis=0)
        w = r.div(r.abs().sum(axis=1).replace(0, np.nan), axis=0).where(n >= least)
        out.append(w * .40 / V[w.columns])
    return pd.concat(out, axis=1)


def fifths(score, V, fams, least=10):
    out = []
    for f in fams:
        s = score[[c for c in FAM[f] if c in score]]
        n = s.notna().sum(axis=1)
        q = (n / 5).round().clip(lower=1)
        r = s.rank(axis=1)
        w = r.gt(n - q, axis=0).astype(float) - r.le(q, axis=0).astype(float)
        out.append(w.div(2 * q, axis=0).where(n >= least).where(s.notna()) * .40 / V[w.columns])
    return pd.concat(out, axis=1)


def same_month(R, lo=10, hi=20):
    """mean return in NEXT month's calendar month over earlier years (known now)"""
    M = R.groupby([R.index.year, R.index.month]).agg(lambda x: x.sum() if x.notna().sum() >= 15 else np.nan)
    ends, rows = month_ends(R), []
    for e in ends:
        y, m = (e.year + 1, 1) if e.month == 12 else (e.year, e.month + 1)
        keys = [(yy, m) for yy in range(y - hi, y) if (yy, m) in M.index]
        h = M.loc[keys] if keys else M.iloc[:0]
        rows.append(h.mean().where(h.notna().sum() >= lo))
    return pd.DataFrame(rows, index=ends)


def turn_of_month(R):
    """1 on the days whose RETURN is the last trading day of a month or the first three of the next"""
    k = pd.Series(range(len(R)), index=R.index)
    g = [R.index.year, R.index.month]
    first = k.groupby(g).transform("min")
    last = k.groupby(g).transform("max")
    return ((k - first) <= 2) | (k == last)


# ------------------------------------------------------------------ turning positions into money
def money(W, R, small, fams=None, daily=False):
    """W: wanted positions at month ends (or by day). Trades at the next day's close, earns from the day after.
    Returns daily profit per $1 of bank after costs, daily total bets, before-cost profit."""
    W = W[[c for c in W if fams is None or OF[c] in fams]]
    r = R[W.columns]
    H = W if daily else W.reindex(R.index).ffill(limit=25).shift(2)
    if not daily:
        alive = r.notna().rolling(10).sum().shift(1) > 0
        H = H.where(alive)
    H = H.fillna(0.0)
    turn = H.diff().abs().fillna(H.abs())
    gross = (H * r.fillna(0)).sum(axis=1)
    c = pd.Series({m: side_cost(m) for m in H}) if small else pd.Series({m: side_cost(m) / 3 for m in H})
    cost = (turn * c).sum(axis=1)
    if small:
        cost = cost + (H.abs() * pd.Series({m: hold_cost(m) for m in H}) / YEAR).sum(axis=1)
    return gross - cost, H.abs().sum(axis=1), gross


def scale(net, bets, gross):
    """same bumpiness for every rule: past days only, a new size once a month, total bets at most MAX_BETS x bank"""
    vol = np.sqrt((gross ** 2).where(bets > 0).ewm(com=60, min_periods=60, ignore_na=True).mean() * YEAR)
    vol = np.maximum(vol, vol.rolling(500, min_periods=1).median())
    k = (RISK / vol).clip(upper=20)
    ends = month_ends(net.to_frame())
    k = k.where(k.index.isin(ends)).ffill().shift(1)
    k = np.minimum(k, MAX_BETS / bets.replace(0, np.nan).rolling(21, min_periods=1).max())
    k = k.fillna(0)
    return net * k, bets * k


def stats(x, bets=None):
    x = x[x.ne(0).cumsum() > 0]
    if len(x) < 60:
        return None
    y = len(x) / YEAR
    cum = x.cumsum()
    m = x.groupby([x.index.year, x.index.month]).sum()
    yr = x.groupby(x.index.year).sum()
    d = {"years": y, "a_year": x.sum() / y, "ratio": x.mean() / x.std() * YEAR ** .5,
         "t": m.mean() / m.std() * len(m) ** .5, "dip": float((cum.cummax().clip(lower=0) - cum).max()),
         "up_years": f"{(yr > 0).sum()}/{len(yr)}", "worst_month": m.min(), "worst_day": x.min()}
    if bets is not None:
        d["bets"] = bets.reindex(x.index).mean()
    return d


def exam_bets(x, bets):
    """one bet a month for the shared exam: stake = average total bets that month, on a $300 bank"""
    out = []
    for (y, m), g in x.groupby([x.index.year, x.index.month]):
        st = float(bets.reindex(g.index).mean()) * BANK
        if st > 1:
            out.append({"ev": f"{y}-{m}", "t": g.index[0].timestamp(), "cost": st, "pay": st + float(g.sum()) * BANK})
    return out


def rules(R, P, C, fams=MAIN):
    """{name: (positions, paper's last data day, traded daily?)}"""
    V, E = ann_vol(R), month_ends(R)
    at = lambda W: W.reindex(E)
    cols = [c for f in fams for c in FAM[f]]
    r, v = R[cols], V[cols]
    LP = np.log(P[cols].where(P[cols] > 0))
    five = LP.rolling(252, min_periods=150).mean().shift(int(4.5 * 252)) - LP
    car = C[cols].copy()
    cm = [c for c in FAM["cmd"] if c in cols]
    car[cm] = car[cm].rolling(252, min_periods=150).mean()      # a year's average: seasons cancel out (as in the paper)
    out = {
        "1 momentum 12 months": (at(trend(r, v, [12])), "2009-12-31", False),
        "2 momentum 3 months": (at(trend(r, v, [3])), "2009-12-31", False),
        "3 momentum 1 month": (at(trend(r, v, [1])), "2009-12-31", False),
        "4 momentum 1+3+12": (at(trend(r, v, [1, 3, 12])), "2016-12-31", False),
        "5 momentum 3+6+12, only up": (at(trend(r, v, [3, 6, 12], True)), "2009-12-31", False),
        "6 strongest vs weakest": (at(ranked(past(r, 12, 1), v, fams)), "2011-07-31", False),
        "7 value (5-year losers)": (at(ranked(five.where(r.notna().rolling(10).sum() > 0), v, fams)), "2011-07-31", False),
        "8 carry": (at(ranked(car.where(r.notna().rolling(10).sum() > 0), v, fams)), "2012-09-30", False),
    }
    if "cmd" in fams:
        sk = r[cm].rolling(252, min_periods=200).skew()
        out["9 lopsidedness, commodities"] = (at(fifths(-sk, v, ["cmd"])), "2014-11-30", False)
    sf = [f for f in fams if f in ("cmd", "idx")]
    if sf:
        out["10 same calendar month"] = (fifths(same_month(r), v.reindex(E), sf, least=8), "2011-12-31", False)
    if "idx" in fams:
        ix = [c for c in FAM["idx"]]
        on = turn_of_month(R)
        w = (.40 / v[ix].shift(2)).where(r[ix].notna())
        w = w.div(w.notna().sum(axis=1).replace(0, np.nan), axis=0)
        out["11 turn of the month, indices"] = (w.mul(on.astype(float), axis=0), "2005-12-31", True)
    return out


# ------------------------------------------------------------------ funds (rules 12, 13, and the paper's own rule 5)
def load_funds(etf):
    p = pd.read_csv(f"{etf}/data/prices.csv", index_col=0, parse_dates=True)
    return p


def fund_rules(p):
    r = p.pct_change(fill_method=None)
    E = month_ends(r)
    m = p.reindex(E)
    faber = ["SPY", "EFA", "IEF", "DBC", "VNQ"]
    on = (m[faber] > m[faber].rolling(10).mean()).astype(float).where(m[faber].rolling(10).mean().notna().all(axis=1))
    W12 = on * .2
    W12["SHY"] = 1 - W12.sum(axis=1)
    y = m / m.shift(12) - 1
    W13 = pd.DataFrame(0.0, index=E, columns=["SPY", "EFA", "IEF"])
    best = np.where(y["SPY"] >= y["EFA"], "SPY", "EFA")
    for i, e in enumerate(E):
        if not y.loc[e, ["SPY", "EFA", "SHY", "IEF"]].notna().all():
            W13.loc[e] = np.nan
        elif y.loc[e, "SPY"] > y.loc[e, "SHY"]:
            W13.loc[e, best[i]] = 1.0
        else:
            W13.loc[e, "IEF"] = 1.0
    eleven = [c for c in p if c != "SHY"]
    s = sum((m[eleven] / m[eleven].shift(k) > 1).astype(float) for k in (3, 6, 12)) / 3
    W5 = (s / len(eleven)).where(m[eleven].shift(12).notna().all(axis=1))      # no loans: $300 cash account
    W5["SHY"] = 1 - W5.sum(axis=1, min_count=1)
    hold = pd.DataFrame(1 / len(eleven), index=E, columns=eleven).where(m[eleven].shift(12).notna().all(axis=1))
    spy = pd.DataFrame(1.0, index=E, columns=["SPY"]).where(m["SPY"].shift(12).notna().to_frame("SPY"))
    six = pd.DataFrame({"SPY": .6, "IEF": .4}, index=E).where(m["IEF"].shift(12).notna(), np.nan)
    return r, {"5 momentum 3+6+12, only up (11 funds)": W5, "12 above the 10-month average (5 funds)": W12,
               "13 dual momentum (3 funds)": W13, "just hold the 11 funds": hold, "just hold US stocks": spy,
               "just hold 60 stocks / 40 bonds": six}


def fund_money(W, r, start, each_way=.0020):
    """each_way: 20c per $100 = a small gap plus a cheap app's currency fee. Returns daily profit, and over cash."""
    H = W.dropna(how="all").reindex(r.index).ffill().shift(2)
    turn = H.diff().abs().fillna(0).sum(axis=1)
    x = (H * r[W.columns]).sum(axis=1) - turn * each_way
    x = x[(x.index >= start) & H.notna().any(axis=1)]
    return x, turn.reindex(x.index)


# ------------------------------------------------------------------ report
def usd(x, nd=0):
    return f"{'+' if x >= 0 else '-'}${abs(x):,.{nd}f}"


def line(name, d):
    if d is None:
        return f"{name:34s} too little data"
    return (f"{name:34s} {d['years']:5.1f}y {usd(d['a_year'] * BANK):>6s}/yr  ratio {d['ratio']:+.2f} t {d['t']:+.1f}  "
            f"dip ${d['dip'] * BANK:4.0f}  up {d['up_years']:>6s}  worst month {usd(d['worst_month'] * BANK):>5s}"
            + (f"  bets ${d['bets'] * BANK:5.0f}" if "bets" in d else ""))


def aqr():
    x = pd.read_excel(os.path.join(DATA, "aqr_tsmom.xlsx"), header=None)
    x = x[pd.to_datetime(x[0], errors="coerce").notna()]
    x.index = pd.to_datetime(x[0])
    x = x.iloc[:, 1:6].astype(float)
    x.columns = ["all", "cmd", "idx", "bond", "fx"]
    return x


def run(pst, etf):
    import exam
    R, P, C, _ = load_futures(pst)
    print("futures", R.index[0].date(), R.index[-1].date(), {f: len(m) for f, m in FAM.items()})
    book = {}
    for name, (W, end, daily) in rules(R, P, C).items():
        print("\n##", name, "| paper's data ends", end)
        for tag, small in (("paper costs", False), ("$300 costs", True)):
            x, b = scale(*money(W, R, small, daily=daily))
            book[name, small] = (x, b, end)
            print(line(f"  {tag}: paper years", stats(x[(x.index >= '1985') & (x.index <= end)], b)))
            print(line(f"  {tag}: after the paper", stats(x[x.index > end], b)))
        a = x[x.index > end]
        h = len(a) // 2
        print(f"  $300 costs, halves after the paper: {usd(a[:h].sum() * BANK)} then {usd(a[h:].sum() * BANK)}")
        for f in MAIN:
            if any(OF[c] == f for c in W):
                y, bb = scale(*money(W, R, True, [f], daily))
                z, _ = scale(*money(W, R, False, [f], daily))
                print(line(f"     {f} alone, after, $300 costs", stats(y[y.index > end], bb)),
                      "| paper costs", usd(stats(z[z.index > end])["a_year"] * BANK))
        c = exam.score(exam_bets(a, b), f"SSRN {name}, years after the paper, $300 costs", tries=13, src="outside/ssrn.py",
                       log="--exam" in sys.argv and name.split()[0] in ("1", "11"), quiet=True)
        print(f"  exam: {c['verdict']}, {usd(c['per100'], 2)} per $100 (luck range {usd(c['lo100'], 2)} to {usd(c['hi100'], 2)}), {c['groups']} months")
    print("\n## with government bonds added (4 families), after the paper")
    for name, (W, end, daily) in rules(R, P, C, list(FAM)).items():
        if int(name.split()[0]) <= 8:
            print(line("  " + name, stats(scale(*money(W, R, False))[0][lambda s: s.index > end])), "| $300 costs",
                  usd(stats(scale(*money(W, R, True))[0][lambda s: s.index > end])["a_year"] * BANK))
    print("\n## AQR's own file, rule 1 (their numbers, before a small account's costs)")
    q = aqr()
    x1, _ = scale(*money(rules(R, P, C, list(FAM))["1 momentum 12 months"][0], R, False))
    mine = x1.groupby([x1.index.year, x1.index.month]).sum()
    q3 = q[["cmd", "idx", "fx"]].mean(axis=1)
    j = pd.DataFrame({"mine": mine.values, "aqr": q["all"].reindex(
        pd.to_datetime([f"{a}-{b}-01" for a, b in mine.index]) + pd.offsets.MonthEnd(0), method=None).values}).dropna()
    print("  months that move together, mine vs AQR (1 = same):", round(j.corr().iloc[0, 1], 2), len(j))
    for nm, s in [(c, q[c]) for c in q] + [("cmd+idx+fx", q3)]:
        for a, b in (("1985", "2009-12-31"), ("2010", "2026-12-31"), ("2024-04-01", "2026-12-31")):
            z = s[a:b]
            print(f"  {nm:10s} {a[:7]}-{b[:4]}: {usd(z.mean() / z.std() * 12 ** .5 * RISK * BANK)}/yr at $45 swings, "
                  f"ratio {z.mean() / z.std() * 12 ** .5:+.2f}")
    funds(etf)
    backward(R, P, C, book)
    return book


def backward(R, P, C, book):
    """Jan's backward look: start from what won. Everything here is found by looking."""
    print("\n## backward look, 12-month momentum, 2010 on")
    W = rules(R, P, C)["1 momentum 12 months"][0]
    x, b, _ = book["1 momentum 12 months", False]
    y = x["2010":].groupby(x["2010":].index.year).sum() * BANK
    print("  by year, paper costs:", " ".join(f"{k}:{usd(v)}" for k, v in y.items()))
    m = x["2010":].groupby([x["2010":].index.year, x["2010":].index.month]).sum().sort_values() * BANK
    print(f"  best 9 of {len(m)} months {usd(m[-9:].sum())}, all months {usd(m.sum())}")
    for nm, f in (("bet up only", lambda w: w.clip(lower=0)), ("bet down only", lambda w: w.clip(upper=0))):
        for small in (False, True):
            print(line(f"  {nm}, {'$300' if small else 'paper'} costs", stats(scale(*money(f(W), R, small))[0]["2010":])))
    g = {c: stats(scale(*money(W[[c]], R, True))[0]["2010":]) for c in W}
    g = sorted(((d["a_year"] * BANK, c) for c, d in g.items() if d), reverse=True)
    print("  markets, $300 costs, each alone, best 8:", ", ".join(f"{c} {usd(v)}" for v, c in g[:8]),
          "| worst 5:", ", ".join(f"{c} {usd(v)}" for v, c in g[-5:]), f"| ahead {sum(v > 0 for v, _ in g)} of {len(g)}")
    print("  just hold everything, same bumpiness, no signal:")
    V, E = ann_vol(R), month_ends(R)
    for f in MAIN:
        r = R[FAM[f]]
        w = (.4 / V[FAM[f]]).where(r.notna().rolling(10).sum() > 0).reindex(E)
        w = w.div(w.notna().sum(axis=1).replace(0, np.nan), axis=0)
        print(line(f"    hold {f}, $300 costs", stats(scale(*money(w, R, True))[0]["2010":])),
              "| paper costs", usd(stats(scale(*money(w, R, False))[0]["2010":])["a_year"] * BANK))
    print("  momentum 12 months at other yearly holding fees (all markets the same):")
    global hold_cost
    keep = hold_cost
    for fee in (0, .005, .01, .02, .03, .04):
        hold_cost = lambda m, fee=fee: fee
        z = scale(*money(W, R, True))[0]["2010":]
        print(f"    ${100 * fee:.1f} per $100: {usd(stats(z)['a_year'] * BANK)}/yr")
    hold_cost = keep
    names = [n for n, s in book if not s]
    z = pd.DataFrame({n: book[n, False][0]["2013":] for n in names})
    mix = z.mean(axis=1)
    mix = mix * RISK / (mix.std() * YEAR ** .5)
    k = pd.DataFrame({n: book[n, True][0]["2013":] for n in names}).mean(axis=1) * RISK / (z.mean(axis=1).std() * YEAR ** .5)
    print(line("  all 11 rules together 2013 on, paper", stats(mix)), "| $300 costs", usd(stats(k)["a_year"] * BANK))


def funds(etf):
    import exam
    p = load_funds(etf)
    r, WW = fund_rules(p)
    print("\n## funds, real $300 bought, no loans, dividends in, 20c per $100 each way;", p.index[-1].date())
    for start in ("2008-05-01", "2012-01-01", "2019-01-01"):
        print(" from", start)
        cash = r["SHY"][r.index >= start]
        for n, W in WW.items():
            x, turn = fund_money(W, r, start)
            d = stats(x)
            ex = x - cash.reindex(x.index).fillna(0)
            if (n[:2], start[:4]) in (("12", "2008"), ("13", "2012")):
                h = len(ex) // 2
                c = exam.score(exam_bets(ex, pd.Series(1.0, ex.index)), f"SSRN {n}, over cash, years after the paper", tries=13,
                               src="outside/ssrn.py", log="--exam" in sys.argv and n[:2] == "13", quiet=True)
                print(f"  -> exam {n}: {c['verdict']}, {usd(c['per100'], 2)} per $100 a month (luck range {usd(c['lo100'], 2)} to "
                      f"{usd(c['hi100'], 2)}); halves over cash {usd(ex[:h].sum() * BANK)} then {usd(ex[h:].sum() * BANK)}")
            eq = (1 + x).cumprod()
            print(f"  {n:42s} {usd(BANK * (eq.iloc[-1] - 1)):>7s} total, {usd(d['a_year'] * BANK):>5s}/yr, over cash "
                  f"{usd(ex.mean() * YEAR * BANK):>5s}/yr, ratio {ex.mean() / ex.std() * YEAR ** .5:+.2f}, deepest dip "
                  f"{100 * (1 - eq / eq.cummax()).max():.0f} per $100, trades ${turn.sum() / d['years'] * BANK:.0f}/yr")


# ------------------------------------------------------------------ checks
def selftest():
    rng = np.random.default_rng(1)
    ix = pd.bdate_range("2000-01-03", "2012-12-31")
    cols = FAM["cmd"][:12] + FAM["fx"] + FAM["idx"][:8]
    R = pd.DataFrame(rng.normal(0, .01, (len(ix), len(cols))), ix, cols)
    V = ann_vol(R)
    E = month_ends(R)
    # 1. no edge in noise, before costs
    a = stats(money(trend(R, V, [12]).reindex(E), R, False)[2])
    assert abs(a["ratio"]) < .8, a
    # 2. a planted slow trend is found
    drift = pd.DataFrame(np.repeat(rng.choice([-1, 1], (len(ix) // 500 + 1, len(cols))), 500, 0)[:len(ix)], ix, cols) * .0008
    T = R + drift
    b = stats(money(trend(T, ann_vol(T), [12]).reindex(E), T, False)[2])
    assert b["ratio"] > 1, b
    # 3. no peeking: changing the future leaves today's positions and past money alone
    cut = ix[2000]
    T2 = T.copy()
    T2.loc[T2.index > cut] = rng.normal(0, .05, T2.loc[T2.index > cut].shape)
    for f in (lambda q: trend(q, ann_vol(q), [1, 3, 12]).reindex(E), lambda q: ranked(past(q, 12, 1), ann_vol(q), MAIN).reindex(E),
              lambda q: fifths(same_month(q, 3, 20), ann_vol(q).reindex(E), ["cmd", "idx"], 5)):
        A, B = f(T), f(T2)
        full = [e for e in E if e <= cut]
        pd.testing.assert_frame_equal(A.loc[full], B.loc[full])
        xa, xb = (scale(*money(w, q, True))[0] for w, q in ((A, T), (B, T2)))
        assert np.allclose(xa[:cut], xb[:cut])
    # 4. a position decided at a month end earns nothing until two days later
    W = pd.DataFrame(0.0, E, ["GOLD"]); W.iloc[5] = 1.0
    G = pd.DataFrame(.01, ix, ["GOLD"])
    g = money(W, G, False)[2]
    k = ix.get_loc(E[5])
    assert g.iloc[k + 1] == 0 and g.iloc[k + 2] == .01
    # 5. a year's holding fee is what it says
    n = money(pd.DataFrame(1.0, E, ["CORN"]), pd.DataFrame(0.0, ix, ["CORN"]), True)[0]
    assert abs(n.iloc[300:552].sum() + .03) < 1e-9
    # 6. turn of the month is 4 days a month
    assert 3.9 < turn_of_month(R).groupby([ix.year, ix.month]).sum().mean() <= 4
    print("selftest ok")


def fetch():
    os.makedirs(DATA, exist_ok=True)
    q = urllib.request.Request(AQR, headers={"User-Agent": "Mozilla/5.0"})
    b = urllib.request.urlopen(q, timeout=60).read()
    assert b[:2] == b"PK"
    open(os.path.join(DATA, "aqr_tsmom.xlsx"), "wb").write(b)
    print("AQR file", len(b))


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c == "run":
        run(sys.argv[2], sys.argv[3])
    elif c == "funds":
        funds(sys.argv[2])
    elif c in ("selftest", "fetch"):
        globals()[c]()
    else:
        print(__doc__)
