# 0DTE options momentum claim: rules fixed before any result (18 Dec 2026)

Written before the test was run. Nothing below is changed after seeing results; anything added later is
marked "found by looking".

**The claim (Reddit, sent by Jan):** buy same-day (0DTE) options on SPX/QQQ and hot chip stocks (MU, AMD,
NVDA, TSLA) 9:30-11:00 and 15:50-15:59 New York time, follow MACD / RSI / VWAP momentum, buy late, sell
early, risk about 5% of the account. No indicator levels or stops given.

**Data:** 1-minute stock bars (Hugging Face `mito0o852/OHLCV-1m`), Jan 2023 - Mar 2026, SPY (stands in for
SPX), QQQ, NVDA, AMD, MU, TSLA. No free minute-by-minute option prices exist, so option prices are made up
with the textbook formula (Black-Scholes, no rates): volatility = VIX (SPY) / VXN (QQQ) of the day before,
stocks = their own last-20-day swing x 1.1. Stocks only on Mon / Wed / Fri (the claim's 0DTE days),
SPY / QQQ every day.

**Signals (one trade per ticker per window per day, the first signal):**
1. VWAP: price above the day's average price (VWAP) and up over the last 5 minutes -> call; mirror -> put.
2. MACD (12, 26, 9 on 1-minute bars): the histogram changes sign -> buy that way.
3. RSI (14): crosses up through 60 -> call; down through 40 -> put.
4. All agree: MACD histogram, RSI above 55 / below 45, VWAP side and 5-minute move all point one way (first
   minute they do).
Control: a coin-flip side at a random minute of the window.

**Windows:** morning entries 9:35-10:50, everything sold by 11:00; late entries 15:50-15:57, sold by 15:59.
Buy at the next minute's open.

**Strike:** a) about 0.30 delta (out of the money), b) at the money.

**Exits:** a) "sell early": +50% take profit, -30% stop, or window end. b) "momentum stall": sell when the
MACD histogram turns against the trade, -30% stop, or window end.

**Costs:** half the gap paid each way: gap = max(1c, 3% of price) on SPY / QQQ, max(2c, 5%) on stocks; plus
$0.65 a contract each way (Interactive Brokers). A no-cost line is shown too.

**Versions counted:** 4 signals x 2 windows x 2 strikes x 2 exits = 32, plus 8 control versions = 40 tries.
Scored with `exam.score` (bets on the same day and window count as one). Halves: 2023-2024 vs 2025-Mar 2026.

**What would count as "works":** a version ahead after costs in both halves with exam verdict "Looks real" or
"Promising". Everything else is "not shown".

**Known soft spots of the made-up option prices:** real 0DTE prices carry extra fear money (buyers usually
pay more than the later swing is worth), the late-day gamma jump and skew are not modelled, and spreads on
cheap options can be wider than assumed. All of these make real results WORSE for a buyer than this test,
except a true jump in volatility inside the window, which the fixed volatility misses (better for a buyer).
