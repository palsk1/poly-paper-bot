# Kraken day-trading on price levels (21 Dec 2026)

Jan's ask: could the r/Daytrading QQQ trader's style (bounce or break of yesterday's high / low, the
pre-market high / low and the day's high / low; quick profit in minutes, a small "runner") work as a Kraken
bot? And: "it doesn't have to be his levels, I want something that works long term."

Rules were written down before any result: `backtest/kdaytrade_prereg.md`. Code: `outside/kdaytrade.py`.
Raw numbers: `backtest/kdaytrade_out.json`.

## What was tested
- Kraken price bets (perps) on BTC, ETH, SOL, XRP, DOGE, 5-minute and 15-minute candles, Jan 2023 - 6 Dec 2026
  (about 4 years, the download of 6 Dec).
- 4 levels: yesterday's high / low, the Asia night session (00:00-08:00 UTC, crypto's stand-in for the
  pre-market), the first 30 minutes after the New York stock open, and the day's high / low so far. First touch only.
- 2 setups: break (close beyond the level, go with it) and bounce (poke through, close back, go against it).
- 3 exits: scalp (+1 / -1 candle sizes), the trader's own style (three quarters out at +1, a quarter runs to
  +3 with its stop moved to the start price), wider (+2 / -1).
- Plus 3 non-level day rules: follow the day's direction for the last 2 hours, fade a big 5-minute jump,
  follow a big 5-minute jump.
- 51 versions. $400 a bet on a $2,000 bank, no borrowing. Bet starts at the next candle's open. Cost 8c per
  $100 each way. Picked on 2023-2024, checked on 2025, 2026 locked.

## Result: all 51 lose, in every stretch
- **Picking years (2023-24):** all 51 lose after costs, from -$0.11 to -$0.20 per $100 bet. That is about
  -$500 to -$9,300 on $2,000 over two years, because they bet a lot (900-15,000 bets).
- **Check year (2025):** all 51 lose again, -$0.09 to -$0.29 per $100.
- **Locked 2026 (scored once, none were picked):** all 51 lose, -$0.08 to -$0.20 per $100; exam "Losing" for
  every one. The best of the batch (US-open break, wider exit, 5 minutes) lost $126 in 11 months on $2,000.

**The key number: before any fee, every rule makes about $0.00.** With no costs at all the 51 rules land
between -4c and +8c per $100 bet in 2026, and the 113,000 level bets pooled made -1c per $100. No coin,
hour, weekday, direction or year sticks out (backward look: BTC -0.9c, DOGE -0.3c, US-open hours -0.1c, best
weekday +0.3c per $100). The price does not care about these levels: after a break or a bounce it is a coin
toss. A coin toss that pays 16c per $100 round trip to play loses about 16c per $100, which is exactly what
every line shows. Win rates sit at 41-44 in 100, the normal number for a +1 / -1 bet after costs.

## Why the Reddit trader can still be telling the truth
- Options on QQQ are a different animal (the gain is leveraged, the fees and gaps are different), and a few
  traders do have real skill reading the order flow live. A rule written on candles can't copy that.
- Most people who day-trade lose: a big study of Brazilian futures day traders found about 97 in 100 who kept
  going for 300+ days lost money, and fewer than 1 in 100 earned more than a minimum wage.
- Reddit shows the winners. The losers don't post.

## Ceiling (rough guess)
- Most it can make in an average day: $0, it loses about $1-4 a day on $2,000.
- Money needed: n/a. Bet size where it stops growing: n/a. A bad day: about -$40 on $2,000.

## Verdict
Dropped, no card. Together with the 6-7 Dec tests (105 daily and hourly chart rules) this is 156 chart rules
on Kraken; none is ahead after costs in fresh months. Don't redo chart / level rules on these coins: the only
ways left to a crypto edge are information or a waiting (maker) side, not chart shapes.
