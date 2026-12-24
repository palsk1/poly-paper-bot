# The Reddit "$23 an hour" Bitcoin 5-minute bot (24 Dec 2026)

Jan shared a post (r/PredictionsMarkets): wallet `0xcd30457c790d8b35a08bcf3f894ad6bb52bc2dd0` "earns about $23 an hour".
Tools: `wallet5m.py whole` (probe `w5w_<address>_140`), `wallet5m_line.py`. Data: `bt_cache/w5w/` in the price store.

## Verdict: the profit is real and looks like skill, not luck. We can see what it does, not how it picks its prices. Our own try at the same idea is at $0. No track.

## Is the money real? Yes
All 781,128 rows since 14 Aug, 31,822 Bitcoin 5-minute rounds: **+$77,827**. Polymarket's own leaderboard says $77,872.
On top it got **$26,046 in seller rebates**, nearly all before 14 Nov. (Rebates are not in the $77,827.)

| Period | What it did | Profit a day | Losing days | Deepest drop |
|---|---|---|---|---|
| 14 Aug-23 Sep | waiting offers to buy both sides | +$1,018 | 1 of 40 | $716 |
| 24 Sep-14 Nov | the same | +$398 | 17 of 52 | $4,137 |
| 22 Nov-14 Dec | the post's method: $400 split, then buy and sell | +$731 | 5 of 23 | $2,179 |

## What it does now
1. About 25 minutes before a round it turns $400 into 400 Up + 400 Down shares (always worth exactly $400 together).
2. During the round it keeps waiting offers to buy and to sell on both sides. About 3,300 small trades a day, $11 each.
3. It never grabs someone else's offer in this period, so it pays no fee. It collects the gap between buyers and sellers, about 1c a share.
4. At the end it holds a bit more of one side (about 70 shares in the middle round). That part is a small coin flip each round.

## Why it wins: the price does not turn against it
16 days, 48,719 of its trades lined up with our speed box's recordings, next to every waiting order in the same rounds:

| Cents a share ahead | At the trade | 5 seconds later | 30 seconds later | At the result |
|---|---|---|---|---|
| This bot | +1.00c | +1.06c | +1.11c (luck range +0.85 to +1.36) | +1.04c |
| All waiting orders | +1.11c | +0.38c | +0.42c | +0.26c |

Everyone who waits gets about 1c up front. Most lose two thirds of it within 5 seconds, because faster buyers take their
offer just as Bitcoin moves. This bot keeps it, on all 16 days (5 s after the trade). At the best price in the book,
waiting orders as a group make -$0.08 per $100; this bot makes +$2.55. Exam on its own rounds: "Looks real" (+$2.09 per
$100 traded, 6,031 rounds). But a wallet shown on Reddit was picked because it won.

## What makes it work? (second look, 24 Dec, Jan: "Yes, sure, go")
**Answer: we can explain about a third of its lead from what is visible. The rest is hidden, most likely a better or faster
price guess and quick cancelling. And the exchange it did this on no longer exists. Nothing to rebuild.**

6.2 million trades on 16 days, 40,204 of them with this bot in them.
- **Fairer yardstick.** The "all waiting orders" row above is pulled up by very big orders. An ordinary small one (each counted
  for at most 20 shares) *loses* about 0.1c a share after 5 seconds; this bot is 1.05c ahead. So its real lead is about 1.1c.
- **No special moment.** Its lead is about 1c at nearly every price, time in the round, gap and holding. 84 of 100 of its trades are
  at the best price, like everyone's. It is not about which rounds or minutes it picks.
- **Small habits.** It trades half as often when Bitcoin has just moved against the order. It is a bit more often the one that sets a new best price
  (45 of 100 trades, 32 for everyone). It likes the side with few shares against it.
- **Test.** A computer model learned from everyone else's trades on the first 8 days what a trade is worth, given Bitcoin's move, the
  order book, time, size and price. On the last 8 days it says this bot's trades should be 0.43c ahead after 5 s; they were
  1.10c. After 30 s: 0.36c against 1.13c. So the visible habits explain about a third.
- **Where the rest sits.** In the worst half of moments others lose 1.6c a share, this bot 0.3c. It is somehow gone when it is about
  to be hit. Trades alone can't show how (pulled offers are invisible).
- The model also saw things known only once the trade happens (its size), so it is a way to explain, not a rule to trade.

**Why it stopped.** 14 Dec, 06:00-08:13 UTC, Polymarket moved to Nex ([notice](https://status.polymarket.com/cmxlnvv0u0bjq1bpdgmc602gc)).
Trading was off, and by their own test placing an order now takes 7 thousandths of a second where it could take 1.4 s
([Decrypt](https://decrypt.co/385084/polymarket-launches-nex-a-rebuilt-exchange-that-places-orders-about-200x-faster)). Many bots were
missing just after the switch, many are back by 23 Dec, this one is not. Whether it broke or no longer pays, we can't tell.

**Sister bots.** Searching the name gave 5 profiles; two others with a similar name trade.

| Wallet | What it is | Result |
|---|---|---|
| `0x0282...9ff5` (`_test_i075_T1`) | the likely sister: only waiting orders, buys only, BTC and ETH 5-minute | BTC +$17,176 since 25 Sep, 0.6-0.8c a share ahead; last trade 14 Dec 06:01, not back |
| `0x11b7...4b0f` (`_test_i075_CAND_11b7`) | still trades, but sports and bits of everything | Bitcoin 5-minute -$1,324; not the same method |
| other `_test_i086` profiles | one lost $1,097 without crypto rounds, one never traded; two not checked | nothing |

"Likely" for the first: it also went quiet on 5 Dec from 18:10 to 19:50 and 19:50 to 21:54 UTC, close to this bot's 18:36-20:20 and
20:21-22:57, while the market traded on. The names alone prove nothing, and the shared stop on 14 Dec hit everybody.

Of the 150 busiest wallets on these rounds (23 Dec, 40 rounds), 91 use only waiting orders, many with the same split trick. So the method
in the Reddit post is common knowledge. The price guess is the secret.

**For our own card:** `btc5_seller` made -$61 on 9-13 Dec (old exchange) and +$40 on 14-22 Dec (switch day and after): about even
on both. All our order-speed facts from before 14 Dec (0.3-0.5 s an order, 150 ms hold) are out of date.

The feature and model scripts were one-offs and are not in the repo; `wallet5m.py sisters` (probe `w5s_<rounds>[_<unix time>]`) is.

## What the post gets wrong
- "Hasn't skipped a single one in 60 days": it did 15,078 of 17,280 rounds, and was off for most of 14-20 Nov.
- "Wins 57 of 100, $2.44 a round" is the whole life. With the $400 method it is 51 of 100 and $2.79 a round.
- Its last trade was **14 Dec, 06:03 UTC**, as Polymarket closed for two hours to switch to a new exchange system ("Nex"). It has not traded since.

## Could we do it?
- Watching it doesn't help: its waiting offers are not public until they are filled.
- Same idea on our side: paper card `btc5_seller` (5 shares, only offers 4c on the safe side of Binance's price, 0.1 s).
  First look, 9-22 Dec, 14 days, 3,984 rounds: **-$22 on $20,330**, about even. A copy only 0.15 s slower: -$449.
  On 9-13 Dec, when both ran all day: the wallet +$4,662, our card -$62. So the idea alone isn't enough.
- Which rule decides its prices can't be read from trades alone. Unfilled and pulled offers are invisible.

Ceiling (rough guess, for the wallet's version): about $730 a day at $400 a round; about $2,400 tied up on average and
$3,500 at most, plus room for a $2,000-4,000 bad stretch, so $6,000 or more; where it stops growing is unknown (it is
under 1 in 100 dollars of the waiting orders); worst day -$873 (-$1,589 earlier). At $300 that would be a tenth of the
size at best. For us: count on $0 until our own card is ahead.

## Traps
- `walletpnl.py` reads at most 300,000 rows of the plain list. For this wallet it cut off most buys but read every
  redeem, and printed "+$3.7 million". For a busy wallet use `wallet5m.py whole` (asks per 6 hours, 98 s for all rows).
- `start` / `end` work on `/v2/activity`.
- A `SPLIT` is money paid in; leave it out and a splitting bot looks like it sells shares it never had.
