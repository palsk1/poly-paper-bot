# Kalshi up/down rounds on stocks, every other short round, and other settings (6 Dec 2026)

Jan: "Does Kalshi have up/down on stocks too? We're doing fx metals so why not stocks too?", "Is it only sp500? Make
it test all up/down markets if we've missed any", and "Don't just test it on exactly the live bot rules. I'm not
opposed on running 2 or 3 bots with different parameters whether they are trading oil, metals or sp."

`k15x.py scan2 | fetch | more | sweep` (paper only, public data). Full printouts: `backtest/kstocks_more.txt`,
`backtest/kstocks_sweep.txt`.

## The short answer

1. **Stocks: only the S&P 500.** Kalshi's 15-minute S&P round started 5 Nov. Nasdaq 100 and Dow Jones 15-minute
   rounds are listed but have never had a round. No single stocks. The hourly S&P round has 0 contracts.
2. **S&P is tiny under every setting.** Real bot's rule: 63 bets in 21 trading days, 1 lost, +$0.05 a day at $4 bids,
   +$0.23 at $20. The nicest setting found (cushion 2.0) shows about +$1.20 a day at $20, on 89 bets, picked after
   looking. It has 25 rounds a day against 96 for a currency or a coin.
3. **Hunting for the best setting does not work.** 840 settings per family. The setting that won the first half of
   the days lost on the second half in 5 of 7 families. Loose settings (low cushion, cheaper prices) look great for
   a month and then give it back.
4. **Three things did hold up**, and they are about WHAT to trade more than HOW:
   - **Oil (Brent + WTI) is not on any card and looks as good as gold and silver.** Real bot's rule, 58 days:
     1,999 bets, 24 lost, ahead in both halves, about +$1.80 a day at $10 bids.
   - **Copper, platinum and palladium are the weak part of the fx metals card.** Pooled they are behind in the
     first half, the second half, and on the live paper card since 28 Nov (111 bets, 4 lost, -$14.74). It is a
     different metal each time though, so this is a weak spot and not a proven loser.
   - **Natural gas works only as a "buy now" bet**: buy from a real seller and pay the fee, with a lower cushion
     (1.5). Picked on the first half, still ahead on the second (1,278 bets, +$2.10 a day at $10). The waiting bid
     on natural gas is about zero.
5. **Two ideas that looked good and failed the live check:** a higher cushion (2.75) for currencies, and "buy now"
   everywhere. On the live paper card the currency bids with a cushion under 2.75 were the best ones (218 bets, 0 lost).

## What I would run on paper (Jan's call, nothing built)

| Card | What | History at $10 bids | Bad day at $10 | Verdict |
|---|---|---|---|---|
| A. Oil | Real bot's rule on Brent + WTI | +$1.84 a day, 34 bets a day, 24 lost of 1,999 | -$36 | Ahead, but could be luck (both halves ahead) |
| B. Natural gas, buy now | From 6 to 1 minutes left, leader at 85c+, cushion 1.5, buy from a real seller, pay the fee | +$2.88 a day, 45 bets a day, 78 lost of 2,617 | -$27 | Ahead, but could be luck on the fresh half alone (+$0.58 per $100, worst case -$0.18) |
| C. fx metals without the small metals | `kc_maker_fxmetal` minus copper, platinum, palladium | small metals cost -$1.19 a day in history | - | small metals: Behind, but could be bad luck; pooled behind in all 3 periods, a different metal each time |
| (S&P 500) | could ride along on card A | +$0.12 a day | -$9 | Ahead, but could be luck, 63 bets |

Rough ceilings (guesses from history, $50 bids): oil about $8 a day with about $150 in the account and a bad day
of -$180; natural gas buy-now about $8 a day, bad day -$120, and only a third of its bids fill whole at $50, so it
stops growing around $20-50 a bid; S&P about 50 cents a day.

All found by looking at history. Cards A and B need 2 weeks of paper bets before they mean anything. The newest
days of oil and gas (28 Nov to 6 Dec, never seen by the sweep) are still downloading; they are the first free check.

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
| Currencies 15-minute | **USD/MXN** (new 23 Nov) | **tested here: thin, behind** | 570 contracts a round |
| Currencies 15-minute | PHP, PLN, SGD, THB, TRY, TWD, ZAR and more | listed, no rounds | - |
| Currencies hourly | about 20 pairs | 0 contracts | - |
| Metals 15-minute | gold, silver, copper, platinum, palladium | paper (`kc_maker_fxmetal`) | fine |
| Metals / oil hourly | gold, silver, WTI, platinum, palladium | almost nobody trades | - |
| Oil and gas 15-minute | Brent, WTI, natural gas | no card. **Re-tested here** | fine |
| Coffee 15-minute | KXCOFFEE15M | listed, no rounds | - |
| Yields 15-minute | 2 / 5 / 10 / 30-year | tested 27 Nov, dropped (small, behind) | thin |
| Yields hourly | 6 series | 0-2 contracts | - |
| **Stocks 15-minute** | **S&P 500** (KXINX15M) | **tested here** | 29,000 contracts a round |
| Stocks 15-minute | Nasdaq 100 (KXNDQ15M), Dow Jones (KXDJIA15M) | listed, no rounds yet | - |
| Stocks hourly | S&P above/below, Nasdaq, Dow, Nikkei, KOSPI | 0 contracts or no rounds | - |
| Temperature hourly | NYC, Miami, Chicago, LA ("above X at 11 am?") | not a price round; download still running | small |

## Test 1: the real bot's exact rule on the new ones

From 5 to 1 minutes left, the leading side's best bid at 95c or more, Kalshi's own settle number at least 2.3 usual
moves from the target, bid 1c in front (join the line when there is no room), one bid a market, hold to the result.
Fills are only contracts really sold into our bid after we placed it. No fee for a waiting bid. The replay looks
once a minute; the real bot looks every 15 seconds, so bet counts are a floor (about two thirds).

| Family | Days | Bid | Bets | Lost | Profit | A trading day | Worst day |
|---|---|---|---|---|---|---|---|
| S&P 500 | 21 | $4 | 63 | 1 | +$1.12 | +$0.05 | -$3.74 |
| S&P 500 | 21 | $20 | 63 | 1 | +$4.91 | +$0.23 | -$18.78 |
| S&P 500 | 21 | $50 | 63 | 1 | +$10.03 | +$0.48 | -$48.14 |
| USD/MXN | 12 | $4 | 114 | 3 | -$1.56 | -$0.13 | -$6.30 |
| USD/MXN | 12 | $20 | 114 | 3 | -$16.45 | -$1.37 | -$33.48 |

Exam: S&P "Ahead, but could be luck" (+$0.46 per $100, luck range -$2.25 to +$3.17). USD/MXN "Behind, but could be
bad luck". Why S&P is so small: with a good cushion the safe side is already at 99c bid / $1.00 offered, prices move
in 1c steps, so we join the back of the 99c line. 161 of 224 bids got nothing. Its one loss: 17 Nov 11:00 New York,
No at 98c, cushion 2.9, the index moved 5 points in 5 minutes.

## Test 2: other settings (the sweep)

840 settings per family, $10 bids: first minute looked at (6, 5, 4, 3, 2 left) x last minute (1 or 2) x best bid at
least (85c, 90c, 95c, 97c) x cushion (none, 1.5, 2.0, 2.3, 2.75, 3.0, 4.0) x style (bid 1c in front / join the line
/ buy now from a real seller with the fee). First half of each family's days picks, second half checks.

| Family | Days | Real bot's rule: first half / fresh half, a day | Best setting on the first half | It made there, a day | On the fresh half, a day |
|---|---|---|---|---|---|
| S&P 500 | 21 | -$0.35 / +$0.55 | 6-1 min, 85c+, no cushion, buy now | +$4.58 | **-$2.20** |
| Oil (Brent, WTI) | 58 | **+$2.42 / +$1.25** | 6-1 min, 85c+, cushion 1.5, in front | +$6.00 | **-$2.67** |
| Natural gas | 58 | -$1.09 / +$1.58 | 6-1 min, 85c+, cushion 1.5, buy now | +$3.65 | **+$2.10** |
| Gold and silver | 50 | **+$4.66 / +$2.11** | 6-2 min, 85c+, no cushion, buy now | +$10.36 | **-$4.26** |
| Copper, platinum, palladium | 50 | **-$0.61 / -$1.78** | 6-1 min, 85c+, cushion 1.5, buy now | +$5.50 | **-$3.48** |
| Currencies (5 pairs) | 50 | +$7.90 / -$0.95 | 6-1 min, 85c+, cushion 2.3, in front | +$11.21 | +$1.16 |
| USD/MXN | 12 | -$0.16 / -$0.79 | 6-1 min, 85c+, cushion 1.5, in front | +$5.81 | **-$7.19** |

What the one-knob tables say (each knob moved alone around the real bot's rule):

- **Cushion is still the knob that matters.** With no cushion or 1.5 the waiting bid loses on the fresh half in
  S&P, oil, currencies, small metals and USD/MXN. 2.0 to 2.3 is where it turns. Higher (2.75-3.0) looked better for
  currencies and oil in history, but the live card says no for currencies (see below), so 2.3 stays.
- **Starting earlier or later (6 to 2 minutes) changes little.** Stopping at 2 minutes instead of 1 helps
  currencies (+$1.54 against -$0.95 a day on the fresh half) and gold and silver a little: the same thing the
  `kc_maker_fxmetal_nolast` card already tests.
- **Cheaper prices (best bid 85c or 90c instead of 95c) add almost no bets** once the cushion is 2.3: a side with
  that cushion is nearly always at 95c+ already.
- **Buy now** gets two to three times more bets where the line is long (S&P, natural gas, small metals,
  USD/MXN) and is about even after the fee, except natural gas where it is ahead in both halves.
- **Join the line instead of 1c in front** is never better.

S&P with other settings, all 21 days (picked after looking, so it flatters):

| Setting | Bets | Lost | A day at $4 | A day at $20 | A day at $50 |
|---|---|---|---|---|---|
| Real bot's rule (cushion 2.3) | 63 | 1 | +$0.05 | +$0.23 | +$0.48 |
| Same with cushion 2.0 | 89 | 1 | +$0.24 | +$1.17 | +$2.68 |
| Buy now, cushion 2.0 | 189 | 1 | +$0.45 | +$1.50 | +$2.71 |
| Buy now, cushion 2.3 | 123 | 1 | +$0.15 | +$0.44 | +$0.54 |

One loss at $20 costs $19, so every row is one unlucky afternoon from zero.

The families at more bid sizes, real bot's rule unless said, all days:

| Family | Bets a day | Lost | A day at $4 | $10 | $20 | $50 | Worst day at $20 |
|---|---|---|---|---|---|---|---|
| Oil (Brent, WTI) | 34 | 24 of 1,999 | +$0.76 | +$1.84 | +$3.53 | +$8.07 | -$71 |
| Natural gas | 13 | 19 of 754 | +$0.11 | +$0.24 | +$0.41 | +$0.41 | -$32 |
| Natural gas, buy now, cushion 1.5 | 45 | 78 of 2,617 | +$1.28 | +$2.88 | +$4.29 | +$7.93 | -$55 |
| Gold and silver | 57 | 16 of 2,839 | +$1.36 | +$3.39 | +$6.71 | +$16.35 | -$27 |
| Copper, platinum, palladium | 32 | 39 of 1,608 | -$0.44 | -$1.19 | -$2.69 | -$8.87 | -$60 |
| Currencies (5 pairs) | 78 | 53 of 3,899 | +$1.53 | +$3.48 | +$5.96 | +$8.52 | -$67 |
| Currencies, stop at 2 minutes | 62 | 38 of 3,109 | +$1.75 | +$4.14 | +$7.57 | +$14.22 | -$34 |

Exam of the real bot's rule per family (all days, luck bar for 7 families): gold and silver "Looks real"; oil,
currencies, natural gas, S&P "Ahead, but could be luck"; small metals and USD/MXN "Behind, but could be bad luck".

## The check on days the sweep never saw: the live paper card

`kc_maker_fxmetal` since 28 Nov, 674 finished bets at $10 (`state/tracks.json`):

| Group | Bets | Lost | P&L |
|---|---|---|---|
| Currencies | 263 | 1 | +$58.06 |
| Gold and silver | 300 | 3 | +$0.61 |
| Copper, platinum, palladium | 111 | 4 | **-$14.74** |
| Currencies, cushion under 2.75 | 218 | 0 | +$56.21 |
| Currencies, cushion 2.75 or more | 45 | 1 | +$1.85 |
| All, 1.5 minutes or less left | 108 | 3 | -$11.01 |
| All, more than 1.5 minutes left | 566 | 5 | +$54.94 |

- Small metals behind again, the third period in a row when pooled. Live it is all palladium (61 bets, 4 lost,
  -$26.12); copper and platinum are ahead live. The 3 Dec loss review said "chance" for palladium alone, and that
  still fits. Pooled, the three are the card's weak part.
- A higher cushion for currencies: no. The low-cushion bids were the good ones live.
- Last-minute bids behind again, as the `_nolast` twin is testing.

## The backward look

Starting from the lost bids of the real bot's rule and asking what they shared (history, filled bids only; "price
says" = how many losses the prices paid for):

- **Oil:** 24 lost, the price says 35. Fewer losses than paid for, in every half-month. Brent 5 (price says 11),
  WTI 19 (price says 24). Nothing stands out by hour, weekday or minutes left.
- **Gold and silver:** 16 lost, the price says 33. The clearest winner.
- **Currencies:** 53 lost, the price says 65. Almost all of the losses have a cushion under 3.5 (52 of 53), and
  the hours 08-12 UTC are a little worse (11 lost, price says 8). AUD/USD is the weakest pair (behind in both halves).
- **Copper, platinum, palladium:** 39 lost, the price says 34. More losses than paid for. But it is a different
  metal each time: copper in history (22 lost, price says 14, behind in both halves), platinum in the second half,
  palladium on the live card (4 lost of 61, -$26; copper and platinum are fine live). Pooled they are behind in all
  three periods, yet no single metal is. So: the weak part of the card, not a proven loser.
- **Natural gas:** 19 lost, the price says 21. Priced about right, which is why the waiting bid makes nothing.

## Traps

- **The best setting of a sweep is the luckiest one.** Report what it did on the half it was not picked on. Here
  that turned +$4 to +$11 a day into a loss in 5 of 7 families.
- "Buy now" fills are counted as the first real buy of that side in the next 60 seconds, at that price and at most
  that many contracts. We would be racing that buyer, so it is a kind count.
- Trade lists cover the last 6 minutes of a round, so no bid earlier than 6 minutes left can be tested with real
  fills on this data.
- A fetch run saves to the price store only when it ends. Put slow series in their own run, or the quick ones wait.
- Kalshi lists series long before they start (Nasdaq, Dow, coffee, a dozen currency pairs). Re-run `scan2` now and
  then: if Nasdaq / Dow rounds start, `python3 k15x.py fetch KXNDQ15M,KXDJIA15M` and `more` test them in minutes
  (add them to `FAMS` for the sweep).

- Hourly temperature rounds (KXTEMPNYCHS and friends) were NOT tested. Kalshi's live number for them is not one
  price but a bundle of readings, so the cushion can't be worked out the same way and the download crashed on it
  (fixed: `live_idx` now skips them). They need their own dig with a weather source.

## Fresh days, 28 Nov to 5 Dec (added 7 Dec)

Nine days the settings never saw, $10 bets, same counting:

| Rule | Bets | Lost | Total | A day | Verdict |
|---|---|---|---|---|---|
| Oil, real rule | 263 | 5 | -$2.16 | -$0.24 | Behind, but could be bad luck |
| Natural gas, buy now (cushion 1.5) | 342 | 14 | -$11.93 | -$1.33 | Behind, but could be bad luck |
| Natural gas, real rule (waiting bid) | 85 | 2 | +$0.66 | +$0.07 | Ahead, but could be luck |

Both leads were slightly behind on the fresh days. Nine days is too few to call either way (oil lost 5 bets where about
3 would be usual), but it is not the confirmation we hoped for. The same download also reached further back (WTI to
31 Jul, gas to 27 Aug): over all older days oil made +$123.98 on 2,260 bets (26 lost) and gas buy-now +$167.38 on 3,126
bets (99 lost), so the long record is still ahead, with quieter early months (about +$1.06 and +$1.80 a day).
The paper cards are the real test.

## What Jan picked (7 Dec)

"All three." Paper cards since 7 Dec, $100 pot, $10 bets, looking every 15 seconds: `kc_maker_oil` (Brent, WTI, the
S&P 500 rides along), `kc_take_natgas` (buys from a real seller, pays the fee) and `kc_maker_fxmetal_nosmall` (the fx
metals card without copper, platinum, palladium). First compare about 21 Dec.

Code: `python3 k15x.py scan2` (probe `nfx_k15x_scan2`), `fetch <series,...>` (probe `nfx_k15x_fetch_<series,...>`),
`more [log]`, `sweep [log]`. Data `bt_cache/nf/k15x/` in the price store (`sweep_<series>.pkl` tables are local only).
