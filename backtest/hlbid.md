# Does the Kalshi bid trick work on Hyperliquid? (4 Dec 2026)

Jan: "Go, good to know" (3 Dec, from the Kalshi perps dig). Tool: `outside/hlbid.py`. Research only, no keys, no orders.

## The answer in one line

**No. Nobody sells there.** In 17 days of history and a 4.5-hour live recording, our waiting bid would have been filled **0 times**. In the last minutes of these windows, every single trade of the near-sure side was a buyer paying the asking price, almost always 99.9c or more. A waiting bid only gets filled when someone sells into it, and on Hyperliquid nobody does. Dropped, no track.

## What we tested

Our real Kalshi bot's rule (kc_maker_safe_usd): in the last 5.5 to 0.75 minutes of a short crypto window, if the coin sits far enough from the line (cushion 2.0, the real bot 2.3) and the likely side trades at 95c or more, put a bid one step in front of the best bid and hold it to the result. Also tried: 90c+ from 10 minutes, fixed bids at 97c, 98c and 99c, and no cushion check at all (8 versions).

Hyperliquid's crypto yes/no bets (HIP-4 "outcomes"), on Bitcoin, ETH and HYPE (no SOL in the short ones):

- 60-second "perp mark" windows (Bitcoin, ETH, HYPE)
- 1-minute candle bets (ETH / Bitcoin)
- 5-minute, 15-minute and 1-hour candle bets (Bitcoin, new since late November)
- "perp trade" windows (90 seconds of trades)
- daily recurring bets at 06:00 UTC (Bitcoin, ETH, SOL, HYPE)

## The data

Hyperliquid keeps no price history for finished bets, so we rebuilt it two ways:

1. **History, 16 Nov to 3 Dec:** every crypto outcome fill of 275 wallets found trading there (54 had outcome fills), joined into one list of 125,988 trades on 3,932 bets with their results. The market-making wallet that takes part in almost every trade is in it, so the list should hold nearly all trades, but not provably all.
2. **Live recording, 3 Dec 18:47 to 23:17 UTC:** the real order book of every window in its last 8 minutes, every 2 seconds, and every trade (177 windows).

## The results

| Version | Bets filled | Lost | P&L |
|---|---|---|---|
| Real rule, cushion 2.0 (history, 727 signals) | 0 | 0 | $0 |
| Real bot, cushion 2.3 | 0 | 0 | $0 |
| 90c+ from 10 minutes | 1 | 0 | +$0.09 |
| Fixed 97c / 98c / 99c bid | 0 | 0 | $0 |
| No cushion check | 0 | 0 | $0 |
| Live recording, 21 signals | 0 | 0 | $0 |

Exam: "Too early to tell" (no bets at all). It doesn't need more time: the problem is how the market works, not luck.

**Why:**

- **Late trades are all buyers.** 1,220 trades at 95c+ on the likely side in the last 5.5 minutes: 0 started by a seller, 1,220 by a buyer. 1,218 of them paid 99.5c or more.
- **The books are one robot.** One market maker quotes almost every window, usually with the likely side offered at 99.8c and the bid far below. In the recording, the likely side's middle bid was 21c on the 5-minute windows, 72c on the 1-minute candle bets and 90c on the 60-second windows, against an offer of 97c to 99.97c.
- **Very little money moves.** The 5-minute Bitcoin windows had 1 trade in 70 windows during the recording, and $10,660 in 17 days of history. The 60-second windows are the busiest: about $23,000 a day.

Kalshi is different because real people sell there late in the window (they cash out, or panic on a jump), and that's what fills our bid. On Hyperliquid, nobody is on the other side except the market maker, and it only sells at about 99.9c.

**Backward look (who won late, and could we copy them?):** the late buyers won 1,218 of 1,220 times, but they paid 99.92c on average. Copying them at their price: -$0.07 per $100 on $207,000 of trades, "Losing". The 2 losses (99.98c each) and the settlement fee eat the 0.08c a share. At 1c more per share it's -$1.06 per $100.

## Four ceiling lines (rough guess)

- **Most in an average day at its best size:** $0. There were no fills in 17 days.
- **Money needed:** nothing useful. A Hyperliquid wallet with USDC on Arbitrum.
- **Size where it stops growing:** the first dollar, because there are no sellers.
- **A bad day:** $0 on our bid. Copying the 99.9c buyers instead: one wrong 1-minute candle costs a whole bet, for example $12 lost against about 1c won per $12 bet.

## Fees and Sweden

- **Fees:** buying (opening) costs nothing. Closing or settling costs a small fee. The fill records show about 0.08c (waiting order) to 0.13c (taking an order) per $1. There are no rebates for waiting orders. At 99.9c, that fee is bigger than the profit.
- **Sweden:** Hyperliquid's terms ban the US, Ontario and sanctioned countries. Outcomes also have a list of excluded places that can change. Hyperliquid has no EU licence. ESMA's view of 3 Jul 2026 is that event contracts on prices count as binary options, which are banned for EU retail traders. That's a legal grey zone at best for Jan. It doesn't matter here, because the trick doesn't work anyway.

## Compared with the other two sites

| Site | Short-window bid trick |
|---|---|
| Kalshi 15-minute crypto | Works: about 1 lost bid in 187, real bot making money |
| Polymarket 15-minute | Lost $1.43 per $100, 1 lost bid in 28 |
| Hyperliquid short windows | Never filled: nobody sells late, the likely side trades only at 99.9c+ |

## How to rerun

- History fetch: probe `out_hlbid_fetch_17` (about 40 min on Actions).
- Live recording: probe `out_hlbid_rec_270` (4.5 h).
- Report: `python3 store.py pull bt_cache/out_hlbid`, then `python3 outside/hlbid.py report`.

**Traps:**

- Specs of finished outcomes come from `settledOutcome` (the `spec` field). `outcomeMeta` only lists live ones, and ironflow refuses keyless bots after 30 calls.
- On the websocket, each trade shows on both the Yes and the No coin, and every reconnect resends recent trades, so dedupe them.
- `candleSnapshot` returns nothing for finished outcome coins.
- GitHub's `bash -e` kills the store push when the script times out (exit 124), so the first 4.5-hour fetch lost everything. Keep `out_` jobs well under 280 minutes.
