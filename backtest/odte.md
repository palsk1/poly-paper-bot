# 0DTE options momentum claim (18 Dec 2026, `outside/odte.py`)

Jan sent a Reddit post: "$100k to $25M in 13 years" by buying same-day (0DTE) options on SPX / QQQ and hot
chip stocks (MU, AMD, NVDA, TSLA) at 9:30-11:00 and 15:50-15:59 New York time, following MACD / RSI / VWAP
momentum, "buy late, sell early", risking about 5% of the account. The author won't say which levels or stops.
Rules were written down before the test: `backtest/odte_prereg.md`.

## Short answer

**Dropped. Every one of 40 plain versions loses money after costs, in both halves (2023-24 and 2025-26).**
The best one loses $3.75 per $100 bet ("Losing", luck range -$4.61 to -$2.91). The coin-flip control loses about
the same as the momentum signals in the morning. And on a $300 pot it can't even start: one morning contract
costs $47-151, more than the 5% ($15) the post says to risk.

## Ceiling (rough guess)

- Most it can make in an average day: **below $0** at any size we tested.
- Money needed: a morning contract is $47-151 (middle price), so the post's "5% a trade" needs a pot of about
  $1,000-3,000. Late-day contracts are $4-9, but those lose the most.
- Size where it stops growing: not reached; it loses from the first contract.
- Bad day: the whole stake of each trade. On the $300 pot sim, the late rule went $300 -> $41 in 52 trades.

## What was tested

- **Data:** free 1-minute stock bars (Hugging Face `mito0o852/OHLCV-1m`), Jan 2023-Mar 2026, 808 trading days,
  SPY (stands in for SPX), QQQ, NVDA, AMD, MU, TSLA. Stocks only on Mon / Wed / Fri (the post's 0DTE days).
- **Option prices are made up**, because no free minute-by-minute option prices exist (CBOE DataShop, ORATS,
  ThetaData, Databento, Polygon all cost money or need an account). The textbook formula (Black-Scholes) with
  VIX (SPY) / VXN (QQQ) from the day before, or the stock's own last 20 days of swings x 1.1.
- **Signals (first one per ticker, window and day):** VWAP side + 5-minute move; MACD histogram flips; RSI through
  60 / 40; all of them agree; coin flip (control).
- **Strike:** about 0.30 delta (out of the money) or at the money. **Exit:** +50% take profit / -30% stop /
  window end, or sell when MACD turns against you.
- **Costs:** half the buyer-seller gap each way (max of 1c or 3% on SPY / QQQ; 2c or 5% on stocks) plus $0.65 a
  contract each way (Interactive Brokers).

## Results (per $100 bet, after costs)

| | morning (9:35-11:00) | late (15:50-15:59) |
|---|---|---|
| best version | -$3.75 (all agree, at the money, MACD exit) | -$12.50 even with fair prices (all agree, at the money) |
| coin flip | -$4.88 to -$8.35 | -$27 to -$70 |
| momentum signals | -$3.75 to -$8.78 | -$20 to -$70 |
| without any costs | about $0 (-$2.75 to +$1.75) | -$8 to -$35 |

Full table: run `python3 outside/odte.py run` (prints both tables; `bt_cache/out_odte/run.txt`).

**Why it loses:**
1. **Morning: the signals can't tell up from down.** From the buy to 11:00 the stock moved the bet's way
   49-50 times in 100, the same as a coin flip (average -1.2 to +0.4 hundredths of a percent, luck range about
   3). With nothing to win, the option costs (about 6 cents per $1 round trip) are a pure loss.
2. **Late: the signal is real but tiny, and the options cost too much.** "Above VWAP and rising at 15:50" did
   keep going to 15:59: 55-57 times in 100, about 2 hundredths of a percent (+$0.14 on a $680 SPY share), both
   halves ahead, about 3 times its luck range (a known effect from research on the last half hour). But a
   15:50 out-of-the-money option costs $0.02-0.09 a share, so a 1c gap plus $0.65 commission is 10-20% of it
   each way. Costs eat 35-45 cents of every $1.
3. **"1000%" days exist but are rare.** A late cheap option was worth 10x its price at some minute in 1-2 trades
   in 100. Most of the rest go to $0 within minutes.

**Fair-price check (best case for a buyer):** VIX was higher than what the stocks really did inside these
windows (real / assumed swing 0.63-1.01). Re-run with the volatility set to what really happened (peeking at
the whole period on purpose): morning versions -$3.51 to -$8.13, late -$12.50 to -$63. Still all losing.

**$300 pot, 5% a trade, whole contracts only:** morning: 0 to 38 of 3,471 trades possible (one contract
too dear), pot $300 -> $35-187 (or it never trades at all). Late: 52 trades, $300 -> $41.

## Soft spots of this test

- Made-up option prices. Real 0DTE prices usually carry extra "fear money" (buyers pay more than the later
  swing), and spreads on cheap options can be wider than assumed: both make reality WORSE than this test. A
  sudden jump in volatility inside the window is not modelled (better for a buyer).
- Only 40 plain versions; the author's "calibrate it yourself" can't be tested and is exactly how fake
  backtests get made (pick the levels that fit the last 5 days).
- The $25M claim itself: one anonymous post, no statements; survivors post, losers don't.

## Can Jan even do it from Sweden?

- Brokers that sell US options to Swedish residents: Interactive Brokers ($0 for a cash account, $0.65 a
  contract), tastytrade, Saxo, TradeStation and others (brokerchooser list). Options need an experience form.
- The $25,000 "pattern day trader" rule: the SEC approved scrapping it in April 2026 (effective 4 Jun 2026,
  brokers have until Oct 2027); the new floor for margin day trading is $2,000. A cash account was never
  limited, but money from a sale is free again only the next day.
- So yes, it is possible to open, but at $300 the contract size (100 shares) makes the 5% rule impossible in the
  morning, and the test says it loses anyway.

## Verdict

Exam (best of 40 versions): "Losing", -$3.76 per $100 on 808 separate days. Dropped, no track. Don't redo with
the same free data. The one real thing found, "late-day keep-going", is worth about 2 hundredths of a percent
per trade: only a big, cheap stock-only trader could use it, not us.
