# A scalable backup strategy? (13-14 Dec 2026)

Jan asked (13 Dec) for a backup to the kc_maker cards and combo 3-6: found by real analysis (signals or our own
model), not just "near-sure bets" or "long shots", fast markets only, on BOTH Kalshi and Polymarket, judged on recent
months (it only has to hold 3-12 months), able to grow with more money. No paper or live track until Jan says go.

Three ideas, tested together. Everything is paper, from public data.

## 1. Sports on both sites, minute by minute (`xsport.py`)

2,389 games, 4 Oct-13 Dec (NBA 426, NHL 396, college football 419, college basketball 386, ATP 333, WTA 295, NFL 134).
Each game: Kalshi's 1-minute bid/ask candles + every Polymarket trade (minute bars), lined up to the minute. Rules picked
on games before 20 Nov, checked on the 751 games after.

- **Who leads?** When they disagree by 2c+ in play, Polymarket moves 3-3.7c toward Kalshi, Kalshi moves about 0.1c.
  Kalshi is the leader, Polymarket follows within the same minute (lag beyond one minute ~0).
- **Buying the lagging site (taker):** loses everywhere. Kalshi taker -7 to -29 per $100, Polymarket taker in play
  -1 to -10, selling 5 minutes later -8 to -18 (a round trip costs about 13c per $1).
- **Waiting bids on Kalshi** (join, step in, anchored to Polymarket): marked 30-60 min later -0.3 to -3 per $100.
- **The one lead: wait on POLYMARKET before the game, 1c under Kalshi's middle price.** Filled only if a Polymarket
  trade went strictly below our bid in the next minute; no fee (maker; Polymarket's maker rebate not counted).

| Polymarket pre-game bid | Pick games (before 20 Nov) | Check games (from 20 Nov) |
|---|---|---|
| at Kalshi's middle | 6,428 bets, held -$3.52 per $100, worth +$0.57 an hour later | 2,544 bets, held +$1.42, +$1.45 an hour later |
| **1c under** | **1,059 bets / 511 games, held +$5.98, +$1.74 an hour later** | **294 bets / 166 games, held +$18.50, +$2.20 an hour later** |
| 2c under | 284 bets, held -$0.94, -$0.98 an hour later | 41 bets, held -$2.47 |

  "An hour later" = what the bet is worth at Kalshi's middle price 60 minutes on: the steadier yardstick, since holding
  to the result swings a lot. In play the same bid loses ($5-10 per $100): only pre-game works.
  By league (all games, held / an hour later): NBA +13.8 / -0.1, NHL +30.4 / +4.1, ATP +8.1 / +4.9, WTA -13.3 / -1.1,
  college football +7.8 / +3.8, college basketball +22.6 / +4.2, NFL -6.2 / +3.5 (few bets).
  Exam (70 tries in this dig): +$8.70 per $100 on 676 separate games, **"Ahead, but could be luck"**; first half of
  the days -$3.40, second half +$21.15 (held), while the one-hour value is ahead in both halves.

  Soft spots: paper fills (a trade below our price does not prove WE were filled; we may be behind other bids), and
  found by looking (70 rules). Only real (paper-live) bids can settle it.

## 2. The Bitcoin 5-minute seller, moved unchanged to ETH and SOL (`btc5seller.py coins`, `maker5m.py`)

The frozen `btc5_seller` rule (4c safe side, 5 shares) on the speed box's ETH and SOL recordings, 25 Nov-12 Dec:
ETH -$787 on $17,581 over 17 days (-$4.47 per $100, 4 days ahead), SOL -$1,168 on $15,648 over 18 days (-$7.46, 1 day
ahead). The Bitcoin card itself was -$36.53 on its first 3 paper days. Doesn't travel. Possible cause: the other coins'
Binance feed on the box is slower (about 2 prices a second). Dropped.

## 3. A bot that re-learns every week, all fast Kalshi markets (`kroll.py`)

Jan's "it can be more fluid" idea. Every week it looks at the last 2-6 weeks of settled Kalshi markets that close
within 2 days (sports, weather, economics, commodities, financials, mentions, politics, crypto...), finds the corners
(category, Yes or No, price band, hours left) that made money at the real ask + fee, and bets only those the next week.
Scored only on weeks it had not seen. Data: 15 Oct-13 Dec (older Kalshi history has no usable hourly prices this
way), 8,990 markets, 44,450 looks, mostly sports.

Blind: every Yes -$3.99, every No -$8.56 per $100. 32 learner settings: from -$41 to +$7 per $100, every luck range
crosses $0, about half the weeks ahead. Middle setting -$0.06 per $100 on 3,558 events. Best of 32 +$6.40, "Ahead, but
could be luck", first half -$5.81, second +$17.90. **Kalshi's mistakes don't last from one week to the next.** Dropped.

Trap: `/historical/markets` ignores the close-time filter (it only filters by series), and its candles name fields
`close` / `low` / `high` without `_dollars`; kroll only uses markets after the historical cutoff (mid-Oct).

## Best candidate: the Polymarket pre-game sports bid (idea 1)

Rough guesses, not proven:
- **Most per average day:** about $3-4 at $10 bids (20 bets a day x about $2 per $100 an hour later; held to the
  result it has looked like more, but that swings). At $50 bids maybe $15-20 IF the fills hold (unknown).
- **Money needed:** $200-300 (bids rest a minute; held bets tie money up until the game ends, 2-4 hours, ~10 open).
- **Stops growing at:** unknown. Polymarket pre-game sports books are $1,000s deep at the top, but our paper fills
  assume we're first in line. Bigger bids get filled more often exactly when the price is falling through.
- **Bad day:** -$40 to -$60 at $10 bids (most bets on one slate of games losing).
- **What would stop it:** Polymarket matching Kalshi faster (bots already do this in play, where it loses), or the
  fills being the bad kind (filled only when the price drops further).

14 Dec, Jan: "Go". Paper card `sport_bid` (`sportbid.py`, daily, listen only) replays every finished game from 14 Dec and counts only the shares really traded under our price.
