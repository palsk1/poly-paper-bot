# Kraken day-trading on price levels: rules written down BEFORE any result (21 Dec 2026)

Jan's ask (21 Dec): a day-trading bot like the r/Daytrading QQQ trader (trade bounces and breaks of
yesterday's high / low, the pre-market high / low and the day's high / low, take a quick profit in minutes,
keep a small "runner"), on Kraken price bets (perps), and "it doesn't have to be his levels, I want something
that works long term".

## Data
Kraken perp 5-minute candles (trade price) from `bt_cache/out_krakenbot/ftdata.tar` (Freqtrade download of
6 Dec, 1 Jan 2023 - 6 Dec 2026). Coins fixed now: **BTC, ETH, SOL, XRP, DOGE** (the five that trade at least
about $10,000 every 5 minutes on Kraken). All times UTC.

## Three stretches
- **Picking years:** 1 Jan 2023 - 31 Dec 2024.
- **Check year:** 1 Jan - 31 Dec 2025.
- **Locked:** 1 Jan - 6 Dec 2026. Looked at once, at the end, for the picked versions only.
  (These months were used by the 6-7 Dec Kraken tests for daily / hourly rules, never for intraday level rules.)

## Money and prices
$2,000 bank, $400 a bet, no borrowing, at most one bet per coin per version (so at most 5 open).
A signal is read at a candle's close; the bet starts at the next candle's open. Cost **8c per $100 each way**
(Kraken's 5c taker fee + about half the buyer-seller gap), also shown at 5c and 12c.
Stops fill at the stop price or the candle's open if it opened past it (whichever is worse). A take-profit
fills only if the candle traded beyond it. Stop and take-profit in the same candle: the stop counts.
Candles with no trading are not signals.

## The levels (4)
1. **Yesterday's high / low** (whole UTC day before).
2. **Asia high / low** = 00:00-08:00 UTC (crypto has no pre-market; this is the quiet night session), used 08:00-24:00.
3. **US opening range** = high / low of the first 30 minutes after the New York stock open (9:30 New York time,
   so 13:30 or 14:30 UTC by season), used for the next 6 hours.
4. **Day high / low so far** (from 00:00 UTC, set at least 1 hour ago), used from 02:00 UTC.

A level counts only on its **first touch**: price stayed on one side of it for the last hour (12 five-minute
candles / 4 fifteen-minute candles). One bet per level and side per day.

## The setups (2)
- **Break:** a candle closes beyond the level -> bet in the break's direction.
- **Bounce:** a candle pokes through the level but closes back on the old side -> bet against the poke.

## The exits (3). R = the usual candle size (average range of the last 14 candles).
- **Scalp:** take profit at +1R, stop at -1R, out after 12 candles.
- **Scalp + runner (the trader's style):** three quarters out at +1R; the last quarter's stop moves to the
  start price and it aims for +3R; stop -1R before that; out after 48 candles.
- **Wider:** take profit +2R, stop -1R, out after 48 candles.

## Candle sizes (2): 5 minutes and 15 minutes.

4 levels x 2 setups x 3 exits x 2 candle sizes = **48 level versions**.

## Three non-level intraday rules (Jan: "doesn't have to be his levels")
- **Late-day follow:** at 22:00 UTC bet the day's direction so far (from 00:00 UTC), out at 24:00.
- **Fade a jump:** a 5-minute candle moves 3R+ -> bet the other way, out after 6 candles (stop -2R).
- **Follow a jump:** same jump -> bet the same way, out after 6 candles (stop -2R).

**51 versions in all** (tries = 51 for the exam).

## Pick rule
A version goes to the locked months only if it is **ahead after 8c costs in the picking years AND in the
check year, with 300+ bets in each**. If more than 5 pass, the 5 with the best per $100 over both. If none
pass, the locked months are still printed for all 51, clearly marked "not picked", for the ledger only.
The verdict is the shared exam's (`exam.score`, tries = 51) on the locked months.
