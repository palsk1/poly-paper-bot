# Kalshi up/down rounds on stocks, and every other short round we don't cover (6 Dec 2026)

Jan: "Does Kalshi have up/down on stocks too? We're doing fx metals so why not stocks too?" and "Is it only sp500?
Make it test all up/down markets if we've missed any."

`k15x.py scan2 | fetch | more` (paper only, public data). Printouts: `bt_cache/nf/k15x/scan2.txt`, `more.txt`.

## The short answer

1. **Stocks: only the S&P 500.** Kalshi's 15-minute S&P round (KXINX15M) started 5 Nov. Nasdaq 100 (KXNDQ15M) and
   Dow Jones (KXDJIA15M) 15-minute rounds are listed but have never had a round. No single stocks. The hourly S&P
   round (KXINXU) had 0 contracts.
2. **S&P with the real bot's rule: tiny.** 21 trading days, 63 bets, 1 lost. +$0.05 a trading day at $4 bids, +$0.23
   at $20, +$0.48 at $50. Exam: "Ahead, but could be luck". It only runs 25 rounds a day (10 am to 4 pm New York,
   weekdays), and the safe side usually sits at 99c with a line of other bidders in front of us, so only 63 of 224
   bids got anything.
3. **The other leftovers are worse.** USD/MXN (new on 23 Nov): thin and behind. Oil and gas: REPLACE_OIL.
   Hourly temperature bets: REPLACE_TEMP.
4. **Nothing to build.** The fx and metals card already holds the families where this rule works.

## Every short round on Kalshi (the wide scan)

All 17,451 Kalshi series, plus every market of the whole exchange that settled in five sample hours (3 weekday US
hours, one Sunday, one night) and lived 2 hours or less. Sports side bets left out.

| Family | Series | Do we cover it? | Size |
|---|---|---|---|
| Crypto 15-minute | BTC, ETH, SOL, XRP, DOGE, BNB, HYPE | real bot + paper | biggest by far |
| Crypto 15-minute | NEAR, Zcash | paper (`kc_maker_safe_usd_new`) | fine |
| Crypto 15-minute | Cardano, Bitcoin Cash, TON, "Crypto Comparison" | no rounds exist | - |
| Crypto 15-minute | Coin Race | no single price to check, tiny | - |
| Crypto hourly | above/below and range, 7 coins | tested 23-24 Nov, dropped (`khourly.md`) | - |
| Currencies 15-minute | EUR, GBP, JPY, CAD, AUD | paper (`kc_maker_fxmetal`) | fine |
| Currencies 15-minute | **USD/MXN** (new 23 Nov) | **tested here** | 570 contracts a round: thin |
| Currencies 15-minute | PHP, PLN, SGD, THB, TRY, TWD, ZAR and more | listed, no rounds | - |
| Currencies hourly | about 20 pairs | 0 contracts | - |
| Metals 15-minute | gold, silver, copper, platinum, palladium | paper (`kc_maker_fxmetal`) | fine |
| Metals / oil hourly | gold, silver, WTI, platinum, palladium | almost nobody trades (27 Nov) | - |
| Oil and gas 15-minute | Brent, WTI, natural gas | tested 27 Nov ("too early"), **re-tested here** | fine |
| Coffee 15-minute | KXCOFFEE15M | listed, no rounds | - |
| Yields 15-minute | 2 / 5 / 10 / 30-year | tested 27 Nov, dropped (small, behind) | thin |
| Yields hourly | 6 series | 0-2 contracts | - |
| **Stocks 15-minute** | **S&P 500** | 23 bets on 27 Nov, **tested here** | 29,000 contracts a round: fine |
| Stocks 15-minute | Nasdaq 100, Dow Jones | listed, no rounds yet | - |
| Stocks hourly | S&P above/below, Nasdaq, Dow, Nikkei, KOSPI | 0 contracts or no rounds | - |
| **Temperature hourly** | NYC, Miami, Chicago, LA ("above X at 11 am?") | **tested here** | small |

## The test

The real Kalshi bot's rule as the fx metals card runs it: from 5 to 1 minutes left, the leading side's best bid at
95c or more, Kalshi's own settle number at least 2.3 usual moves away from the target (cushion 2.3, no 1.5 fix), bid
1c in front (join the line when there is no room), one bid a market, hold to the result. Fills are only contracts
really sold into our bid after we placed it. No fee for a waiting bid on these series. The replay looks once a
minute; the real bot looks every 15 seconds, so treat the bet counts as a floor (about two thirds).

REPLACE_TABLES

## What it means in dollars (rough guess)

S&P 500, the only stock round:

- Most it can make on an average day: about 25 cents at $20 bids, 50 cents at $50 bids.
- Money needed: one bid at a time, so $20-50.
- Where it stops growing: it never really starts. 3 bets a trading day.
- A bad day: one lost bid, -$19 at $20 bids, -$48 at $50. That is 80-100 days of its profit.

## Why the S&P round is so small for us

- 25 rounds a day against 96 for a currency pair or a coin, and no weekends.
- With 3 minutes left and a good cushion, the safe side is already at 99c bid / $1.00 offered. Prices move in 1c
  steps, so we can only join the back of the 99c line. 161 of 224 bids got nothing.
- Without the cushion the bid loses (8 lost of 167, -$0.44 a day), like everywhere else.
- The one loss: 17 Nov, 11:00 New York, No at 98c with a cushion of 2.9. The index moved 5 points in 5 minutes.

## Traps

- The 27 Nov scan missed nothing that trades, but a name filter alone can't prove that: `scan2` reads every settled
  market in sample hours and groups by how long it lived.
- A fetch run saves to the price store only when it ends. Put slow series (temperature: thousands of small markets)
  in their own run, or the quick ones wait behind them.
- Kalshi lists series long before they start (Nasdaq, Dow, coffee, a dozen currency pairs). Re-run `scan2` now and
  then: if Nasdaq / Dow rounds start, `python3 k15x.py fetch KXNDQ15M,KXDJIA15M` and `more` test them in minutes.

Code: `python3 k15x.py scan2` (probe `nfx_k15x_scan2`), `fetch <series,...>` (probe `nfx_k15x_fetch_<series,...>`),
`more [log]`. Data `bt_cache/nf/k15x/` in the price store.
