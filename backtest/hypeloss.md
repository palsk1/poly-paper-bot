# Could the HYPE loss on 6 Dec have been avoided? (6 Dec 2026)

Jan: "make a review of this loss and see if it could've been avoided". The real Kalshi bot lost $8.85 on
`KXHYPE15M-26DEC061230-30` (No at 98.3c, 9 contracts). Research only, the bot is unchanged.

**Short answer: no.** It was a real swing, not a bug, and every rule that would have skipped this bid also skips
wins worth more than the losses it saves.

Sources: the bot's own log (private `poly-live-logs`), the speed box log of 6 Dec (Binance HYPE and Kalshi's best
bids by the second), and Kalshi's own trade list (4,301 trades) and per-second settle number for this window.

## What happened (Stockholm time)

The bet: "HYPE ends the 18:15-18:30 window under its starting price." The starting price (the line) was $61.79.

| Time | HYPE vs the line | Kalshi's price for our side ("No") | What happened |
|---|---|---|---|
| 18:15 | on the line | about 57c | window opens |
| 18:22 | 41c under | 97c | HYPE has slid for 7 minutes |
| 18:23:30 | 29c under | 86c | short bounce |
| **18:24:34** | **30c under (Binance: 35c under)** | **98.3c** | **the bot bids, 5 min 26 s left, cushion 2.54 (bar is 2.3)** |
| 18:24:35 | same | 98.0c | filled, all 9 at once, less than a second later |
| 18:26 | 27c under | 93c | HYPE starts to climb |
| 18:27 | 15c under | 85c | still climbing |
| 18:28 | 8c under | 63c | |
| 18:29 | 1c over | 15c | crosses the line |
| 18:30 | **4.5c over** | 0c | lost |

- **Not a data problem.** Binance's price was fresh and agreed with Kalshi's own number (5c apart). The cushion was
  worked out right.
- **Not a close call on the result.** Kalshi's result number was $61.834 against the line $61.7895. HYPE had to
  climb 30c in five minutes and it climbed 35c. No single jump, a steady climb.
- **The fill came at once.** We stood behind 31 contracts in line. Under one second after our bid one seller sold
  into every buyer from 98.3c down to 98.0c (about 150 contracts) and took our 9 on the way. No part fill, and no
  time to pull anything.
- **Every coin jumped together.** In those five minutes all 7 coins rose about 50c per $100 (Bitcoin 56c, Solana
  60c, XRP 48c). HYPE rose the most, 77c per $100, about 3.3 times its usual five-minute swing. The bot's other bid
  that minute, XRP "No" at 98.8c, survived and won 10c.
- **Nothing looked jumpy beforehand.** HYPE's last five minutes before the bid were calmer than its last hour.
- The fast paper twin `kc_maker_mid_fast` made the same bid and lost $9.80. The slower paper twins did not look in
  that minute.

## Would any rule have skipped it, and what does that rule cost?

Counted on the real bot's own bids (2,250 filled since 22 Nov, 6 lost, +$50.42). Small numbers, so the long history
tests named in the last column weigh more.

| Rule | Skips this loss? | What it costs |
|---|---|---|
| Higher bar: cushion 2.6 instead of 2.3 | Yes | Since the 2.3 bar (23 Nov) 917 real bids had a cushion of 2.3-2.6. All 3 losses since then sit there ($18.78), but so do wins worth $36.21. Skipping them leaves the bot **$17 poorer**. |
| Drop HYPE | Yes | HYPE since 23 Nov: 338 bids, 1 lost, still +$4.34. In 64 days of history HYPE lost 5 of 1,310 bids, the same as the other coins (`backtest/kgrow15.md`). |
| No bids with 5+ minutes left | Yes | 597 real bids, 2 lost, +$15.29. Skipping them costs $15. |
| Sell when our side's price drops | Would have lost about $1 here instead of $8.85 | Tested on 7,533 history bids on 2 Dec: selling under 90c turns +$609 into +$529, because 96 of 128 sold bets would have won (`backtest/kwarn.md` part 5). |
| Pull the bid when the price turns | No | Filled in under a second. In history half the bids are hit within 4 seconds (`backtest/kwarn.md` part 6). |
| A "jumpy market" warning | No | HYPE was calmer than usual before the bid. Tested on 141 days on 2 Dec: no (`backtest/kwarn.md`). |

## How to read this loss

- A win pays about 6c at today's bid size and a loss costs the whole bid, so this one loss ate about 145 wins, close
  to a day's work. That is how this bet is built. After the loss the day stood at -$0.47 on 138 bids.
- History says about 1 lost bid in 200. The real bot has had 1 in 375, so it has been a bit lucky so far. More of
  these will come and they are counted in the profit numbers.
- It is the biggest loss in dollars only because the bid now grows with the account (a tenth, Jan's rule of 1 Dec).
  The earlier five losses were $3.85 to $5.95.

## One thing to keep watching (no change proposed)

All 3 losses since 23 Nov had a cushion of 2.3-2.6. That band is still ahead: +$0.46 per $100 against +$0.66 for
bigger cushions. Three losses are too few to say the band is bad. Look again when it has about 2,000 bids
(about two more weeks).
