# Speed check on Jan's Stockholm box: first score (18 Nov 2026)

Box "speedcheck" (Lightsail Stockholm, $12, listen only: `quoter/speedcheck.py`). It has run since 17 Nov 14:55 UTC. Logs are in the release `speed-data`. This score covers 20.4 hours and 239 Bitcoin 5-minute windows with results.

## Connection
- Round trip to Polymarket's order server: median 60-72 ms, so about 30-36 ms one way.
- Round trip to Binance `/time`: about 260 ms.
- Polymarket's market feed dropped 13 times in 20 h ("slow consumer"). Each drop lasted a few seconds and reconnected by itself. CPU runs at about 8-10%, under the 20% baseline.

## The question
After the box hears Bitcoin jump (a side's fair price moves 3c+ within 2 s), are Polymarket's sell offers on the side Bitcoin jumped toward still at the old price, and does buying them pay?

- Fair price: Phi(ln(S/S0) / (sigma sqrt(t left))), with sigma from the last 15 minutes.
- Purchase: the best ask the box saw `d` ms after hearing the jump, up to $25.
- Costs: taker fee 0.07 x p x (1-p), no rebate.
- Held to Polymarket's result.
- Luck range: resampling whole windows.
- Command: `python3 quoter/speedcheck.py edge speed-*.jsonl.gz`.

| Price heard first from | 0 ms | 100 ms | 200 ms | 500 ms | 1 s |
|---|---|---|---|---|---|
| Binance, asks 40-95c | +6.02 | **+5.31** (range +2.3 to +8.3) | +3.96 | +1.40 | -0.42 |
| Coinbase, asks 40-95c | +4.58 | +3.87 | +3.36 | +1.00 | -0.21 |
| Chainlink, all asks 5-95c | -0.32 | -0.35 | -0.44 | -0.53 | -0.64 |

Per $100 bought, after fees. Binance at 100 ms: 3,056 jumps, $56,565 bought, +$3,003. Both halves of the day are ahead (+5.1 / +5.6), and it is still +$1,829 without its 10 best windows.

## Reading it
- **What's in favour.** The profit fades smoothly as we get slower, and is gone by about 1 s. That is what a real speed edge looks like. It matches GoodFallen's fills, which made +$21 per $100 right after a Bitcoin move his way (`backtest/wallet5m.md`). Chainlink, the slow settle price, shows nothing, as it should.
- **Found by looking.** Asks under 40c were lumpy: 10 lucky long shots made the whole profit at 5-95c, and the 5-40c band lost. The 40-95c band was chosen after seeing that. The model's "1c+ under fair" filter does worse than buying every jump, because the model is overconfident near 0c and 100c.
- **Paper fills.** We assume we'd get the offer we saw. Our view of the book is itself about 30 ms old, and faster firms would take some of these offers first.
- **One day.** That's 239 windows, and jumps inside one window move together.

Next: score again after a full week, on days this cut never saw. Kalshi and other coins come after that (scout #3).

## Week score: 19-24 Nov, days the first cut never saw (scored 25 Nov)
Same rule, same band (asks 40-95c), same $25 cap, nothing re-tuned. 1,723 windows over 6 days.

| Price heard first from | 0 ms | 100 ms | 200 ms | 500 ms | 1 s |
|---|---|---|---|---|---|
| Binance, asks 40-95c | +3.05 | **+2.73** (range +1.5 to +3.9) | +2.09 | +0.00 | -1.38 |
| Coinbase, asks 40-95c (100 ms) | | +2.06 | | | |

Per $100 bought, after fees. Binance at 100 ms: $517,567 bought on paper, +$14,128.

- **Exam** (`exam.score`, one bet per window): **"Looks real"**, the first idea in the ledger to get it. +$2.73 per $100, luck range +$1.60 to +$3.86, both halves ahead (+$2.35 / +$3.12), worst case per $100 +$0.28.
- **Smaller than the first day:** about half of the +$5.31. It still fades the same way with delay, and is gone at half a second.
- **Every day ahead:** 19 Nov +2.67, 20 Nov +2.70, 21 Nov +1.71, 22 Nov +7.45, 23 Nov +1.83, 24 Nov +1.04. Without its 20 best windows: still +$10,997.
- **Biggest wins are ordinary:** full $25 buys at about 40c that won (+$36 each). No odd prices or broken trades. Worst windows: -$537 and -$471.
- **By price, at 100 ms:** 5-40c +$12.10 per $100 (12,063 jumps, +$22,392), 40-60c +$3.77, 60-80c +$2.62, 80-95c +$1.33. The cheap band that the first day threw out did best on the new days. Its profits are lumpy, but it was not just one lucky day.
- **Who hears first:** 39,509 jumps heard by both Binance and Coinbase. Coinbase was first 22,666 times and Binance 16,679 times; the median gap was only 17 ms. Binance still made more money. Its jumps are cleaner because it trades more.
- **Feed drops:** Polymarket's market feed dropped 9-15 times a day, each time for a few seconds. Coinbase dropped 0-5 times a day, Chainlink 0-4, and Binance twice in the week. None of this changes the result.

### What this does not tell us
- **Paper fills.** We assume we got the offer we saw. Our view of the book is about 30 ms old, and faster firms take some of these offers first. Only a tiny real test can measure that.
- **Size.** Most jumps had only $5-25 on offer. A day's $86k bought on paper is spread over thousands of jumps of a few dollars each.
- **Real money** would need a Polymarket key on Jan's server, and Claude never handles keys. Whether Kalshi may be used from Sweden is Jan's check before any real money there.

## Second test (built 25 Nov, Jan 19 Nov: "remember to do that in the next test")
The same box, still listen only (no key, no login, no order code; the selftest refuses `/portfolio` and Kalshi's key header). It adds:
1. **Faster Bitcoin sources:** Bitstamp, Kraken and Binance futures (`bs`, `kr`, `bf`). `speedcheck.py lead` shows which one hears a jump first, and `edge` scores each one the same way.
2. **Kalshi 15-minute crypto** (the kc_maker coins: BTC, ETH, SOL, XRP, DOGE, HYPE, BNB):
   - The box reads the top of the book every second in each window's last 7 minutes, and every 10 s before that, and logs each read's round trip.
   - Just after each close it saves the whole trade list and the result.
   - It also adds Binance prices for the other six coins.
   - `speedcheck.py kcancel` asks: if a fast box pulled a kc_maker_safe-style bid when Binance turned, how many losing fills would it dodge, and how many winning fills would it give up?
3. **Polymarket ETH and SOL 5-minute windows**, next to Bitcoin (`edge eth ...`, `edge sol ...`).

Score after a week (about 2 Dec): `lead`, `edge`, `edge eth`, `edge sol`, `kcancel`. If the box's CPU sits above 20% for long, turn off the extras with `SPEED_POLY_COINS=btc` and `SPEED_KALSHI=0` in `~/.quoter.env`.

## Who the speed firms are, and when they are slow (25 Nov, Jan: "research speed firms")
**What's public:**
- In January 2026 Polymarket put a taker fee on the 5- and 15-minute crypto windows. The fee is highest near 50c and pays the makers' daily rebate ([Finance Magnates](https://www.financemagnates.com/cryptocurrency/polymarket-introduces-dynamic-fees-to-curb-latency-arbitrage-in-short-term-crypto-markets/)).
- On 18 Feb 2026 it dropped the 0.5 s wait on taker orders. Makers now have to pull an old offer within about 0.1-0.2 s or lose it ([AiCoin](https://www.aicoin.com/en/article/518164)).
- Bot writers now say "be the maker, not the taker": the best bots live on rebates and quick cancels. GoodFallen's 4 in 5 profit dollars were rebates (`backtest/wallet5m.md`).
- Live bot write-ups say the lag is unstable: sometimes 200-400 ms, sometimes about zero ([dev.to](https://dev.to/benjamin_martin_749c1d57f/live-lessons-from-running-a-5-minute-polymarket-crypto-bot-273m)).
- Since 7 Aug 2026 the windows settle on a 30-second Chainlink average, not a single tick ([casatrick](https://casatrick.substack.com/p/polymarket-twap-latency-trading-bots)).
- Polymarket's fee page now lists a rate of 0.05 for the Bitcoin 5-minute windows ([docs](https://docs.polymarket.com/trading/fees)). Our scoring uses 0.07, which we measured on real fills on 17 Nov. If 0.05 is right, our numbers are about $1 per $100 too low near 50c. We keep the stricter number.

**What our own log says** (19-24 Nov, Bitcoin, Binance at 100 ms, asks 40-95c, the same bets as the week score; every cut below was found by looking):

18,456 times an old-price offer was still up when the box heard the jump:
- **2 in 3 ended with someone else buying it** (a racer), a median 427 ms after we heard the jump.
- **1 in 3 ended with the maker pulling it**, a median 244 ms after.

So the typical racer is slower than our 100 ms. The fastest ones aren't. That is the 0 ms vs 100 ms gap: +3.05 vs +2.73.

| Cut | Per $100 |
|---|---|
| Offer under $5 / $5-25 / $25-100 / $100+ | +5.50 / +3.60 / +3.60 / +1.22 |
| Weekend (2 days) / weekdays | +4.29 / +2.05 |
| 09-12 UTC (Europe morning) / other 3-hour blocks | -1.40 / +1.59 to +5.23 |

The big offers are the weakest. Those are likely the pros' own quotes, pulled in time or left up on purpose. The time-of-day cut is 8 blocks over 6 days: treat it as noise until more weeks agree.

A London box would save about 25 ms. At $0.32 per $100 for each 100 ms, that's about $0.08 per $100: not worth it.

## The real bot's first orders, and Polymarket's 150 ms wait (26 Nov)

- **Real orders:** 10 orders from 16:32 to about 17:25 UTC. 9 were killed: the all-or-nothing order found the offer gone. 1 filled: Down at 64c, lost. Order times were 270-1,009 ms, from sending to Polymarket's answer.
- **Why it can't be much faster:** Polymarket holds every buy on its crypto windows for **150 ms** before matching it (their changelog: 250 ms → 50 ms on 17 Aug, 150 ms since 4 Sep 2026). That gives sellers time to pull old offers. With about a 65 ms round trip from Stockholm, no order comes back in under about 220 ms. So the 270-340 ms orders are near the floor, and only the slow ones can be helped (keep the line open: PR #216).
- **Signing:** about 5 ms per order on a throwaway test key (eth_account, this workspace). Signing orders ahead isn't worth building.
- **Re-score with the real bot's price rule** (20-25 Nov, Binance, seen ask 40-95c, offer under $100 and big enough for the bet, $2 or 5 shares; filled only if the best ask `d` ms later is at most the seen ask + allowance and has enough shares; scratch script, not in the repo):

| Fill rule | 250 ms | 300 ms | 500 ms |
|---|---|---|---|
| Paper rule (pay the ask then) | 99 in 100 filled, +$3.14 | 99, +$2.77 | 98, +$1.67 |
| Same price or better (live bot today) | 51 in 100, +$4.63 | 45, +$4.33 | 33, +$4.32 |
| Up to 1c more | 69 in 100, +$3.87 | 64, +$4.02 | 49, +$3.85 |
| Up to 2c more | 80 in 100, +$3.50 | 76, +$3.36 | 62, +$3.16 |

Per $100 bought, after the 0.07 fee. 16,104 jumps. The cuts were picked after looking. The real bot filled 1 of 10, well under these, so the paper fills look too kind. Only more real orders can settle it. The allowance is `PSPEED_EXTRA_C` (default 0, at most 3c); Jan picks.

## The first 12 seconds of a window are blind (26 Nov evening)

Of the real bot's first 49 orders, 15 went out in the first 6 s of a window: all 15 were killed, and for 8 of them the
speed box still showed the offer up with plenty of shares. The cause is in our own feed code (`market()` in
`live/pspeed_live.py` and `quoter/speedcheck.py`): the Polymarket socket is closed and reopened when a window ends and
again when the next one is listed about 10 s later, so in seconds 1-11 the book updates come 5 times slower than
after (found by the swing-trading thread). Orders in those seconds trade on stale offers.

Re-score of the same 20-25 Nov jumps (16,104 tried), split by seconds into the window:

| | paper rule, 100 ms | same price +1c, 300 ms | same price +1c, 500 ms |
|---|---|---|---|
| all | +$4.16 per $100 | +$4.02 | +$3.85 |
| first 12 s (1,500 jumps) | +$6.02 | +$6.06 | +$6.08 |
| after 12 s (14,604 jumps) | +$4.00 | +$3.80 | +$3.54 |

So the stale seconds are less than 1 in 10 of the money and the result doesn't rest on them: after 12 s it is still
about +$3.50 to +$4.00 per $100 on paper. PR adds `PSPEED_SKIP_FIRST_S=12` (no real orders in a window's first 12 s).

**Feed fix on the speed box (27 Nov, Jan: "do the feed fix"):** `quoter/speedcheck.py` now keeps one Polymarket
socket open and adds the next windows (up to two ahead) and drops old ones with subscribe / unsubscribe frames
(`market_socket`), so recordings from the restart on have full book updates in seconds 0-11 too. Logs note
"market feed connected / added". The real bot (`live/pspeed_live.py`) still reconnects and keeps its 12 s skip until
a few days of these recordings show whether the early seconds are worth betting on.

## 2 Dec score: 11 days, three coins, the real bot's own rule

Scored from the speed box recordings 21 Nov-1 Dec (release `speed-data`; ETH and SOL recorded since 25 Nov) with
`speedcheck.score` per day and coin, then priced the way the real bot buys:

- jumps in a window's first 12 s skipped;
- offer seen at the jump 40-95c, under $100, with room for 5 shares; bet = 5 shares or $2, whichever is more;
- filled only if that offer is still there 300 ms later at most 1c dearer (all or nothing);
- at most 2 bought bets per window (the real bot's cap since 27 Nov: killed orders no longer count, one order at a time, 3 s apart);
- fees: 0.05 on Bitcoin, 0.01 on ETH / SOL (from 21 Nov; `speedcheck.score` and `edge` still default to 0.07, `edge --fee` overrides).

| Coin | Bets (windows) | Per $100 at 300 ms | Luck range | 100 ms | 500 ms | Exam |
|---|---|---|---|---|---|---|
| Bitcoin, 11 days | 5,767 (3,016) | **+$5.65** | +$3.94 to +$7.35 | +$6.06 | +$5.36 | **Looks real** (worst case +$2.01) |
| Ethereum, 7 days | 3,366 (1,744) | +$1.89 | -$0.31 to +$4.08 | +$3.93 | +$1.08 | Ahead, but could be luck |
| Solana, 7 days | 3,507 (1,767) | -$1.91 | -$4.19 to +$0.37 | -$1.46 | -$1.71 | Behind, but could be bad luck |

Bitcoin on paper: every day ahead (23 Nov +$0.05 the weakest, 22 Nov +$11.01 the best), the 10 best windows make $58
of the $1,021, so no handful of bets carries it. Cheap sides pay most (40-50c +$12.6 per $100, 80c+ about +$1). With no
window cap the same days give +$4.76 per $100 on three times the bets. 24 versions looked at.

**First 12 s with the fixed feed (27 Nov 08:37 UTC on, 5 days, 300 ms):** Bitcoin +$2.67 per $100 on 773 bets (luck
range -$2.6 to +$7.9) against +$4.94 after 12 s; Ethereum +$6.60 (1,002 bets), Solana -$2.25. The feed fix works (on
29 Nov the first seconds got as many book updates as the rest, 6 reconnects all day), but the early seconds are not
better for Bitcoin: keep the real bot's 12 s skip.

### The real bot says the paper fill is the wrong kind

The real bot (`pspeed-live`, live 26 Nov 16:32 to 27 Nov 09:40 UTC, then the -$15 total stop) sent 165 Bitcoin orders
and bought 19: 10 won, 9 lost, -$14.66 in real cash. Each order was matched to the same jump in the speed box log
(152 matched):

- For 117 of them the box saw the offer still there 300 ms later. Paper calls those fills; Polymarket bought 19. So
  real fills ran about **1 in 6 of the paper fills**.
- The 17 matched bought orders would have made **-$13.20 per $100** at the offer seen. The 135 killed ones would have
  made **+$3.00**.

17 bets is far too few to be sure (one bet swings about $70 per $100), but it points one way: the offers we beat
others to are the ones the fast traders let go. Paper can't see that, so the paper +$5.65 is the best case, not a
forecast.

### How much it can make at most (rough guess)
- **Average day at its best size:** paper says about $1-8 a day at 50 bets of $2-5, if 1 in 6 to all of the paper
  fills are real; the real result so far is -$15 in under a day of betting, so the honest answer is "unknown, maybe
  below $0".
- **Money needed:** $15-30 (at most $15 out at once).
- **Stops growing:** around $25 a bet, where the small offers run out; Polymarket's 5-share minimum sets the floor.
- **Bad day:** -$5 (the day stop), -$15 in total before it locks itself.

**Verdict:** paper "Looks real" for Bitcoin, ETH maybe, SOL no. Real money says the fills we can get are the bad
ones. No restart with the same rule unless Jan wants to buy more evidence (delete `~/live-data/STOP-pspeed`, which
gives another $15 of room).

## Who took them: the offers the real bot missed (2 Dec, `whotook.py`)

Jan asked the fair question: if the slow part is Polymarket's own handling, what "better gear" beats us? So each of
the 146 killed real orders (26-27 Nov) was lined up with the speed box's recording of the same moment: the offer the
bot saw, when it vanished, and whether trades took it (Polymarket's own match time is in the trade feed). Both boxes'
clocks agree to 1-2 ms (checked on 160 of 165 Binance ticks).

| What happened to the offer | Killed orders |
|---|---|
| Another buyer took it | 56 |
| The seller pulled it (gone with no trades) | 60 |
| A bit of both | 11 |
| Recording can't say (blind first seconds before 27 Nov, or still shown 3 s later) | 19 |

So both suspects are guilty, about half each.

- **The sellers.** Polymarket holds every buy on these windows 150 ms on purpose (docs changelog, 4 Sep 2026; it was
  250, then 50, then 150). A seller's cancel is not held. 18 of the 60 pulled offers were gone within 185 ms of us
  hearing the jump, before any order of ours could have been matched at all.
- **The other buyers.** In 25 of the 56 cases the first buyer was matched within 150 ms of the moment we heard the
  jump. With the 150 ms hold that means their order was sent before we had heard anything. They do not react
  faster, they know earlier (a better signal than "Binance moved 3c", or a private line from Tokyo).
- **Our own order.** Binance ticks reach Stockholm about 128 ms after they happen. Our order was answered in
  0.24-0.44 s when it bought and about 0.8 s when it was killed; half the offers were gone by 0.4 s.

### What people with better setups report (read 2 Dec)

- A builder with a server in London, 6 ms from Polymarket's book, same strategy (Reddit r/PredictionsMarkets,
  18 Nov 2026, "Polymarket bot makes money every day on paper and nothing live"): green on paper every day, flat or
  bleeding live, about 96 of 100 cheap offers gone when the order lands. "Their cancels skip the wait; our order
  doesn't." Being the waiting buyer instead gave zero. A Kalshi maker in the replies: "You're not going to win a
  speed game with the taker delay."
- A team that Polymarket let into its own co-location (15 ms from the engine), Binance + Deribit signal, prediction
  model (GitHub `tr4m0ryp/polymarket-latency-arb`, Nov 2026, abandoned): 2.44c per $1 before fees, which loses after
  the fee unless a fifth of the fee comes back, and that takes about $5.8 million traded a month. And "the fastest
  incumbents are matched 110 to 170 ms before us... money does not buy the second." Same gap as ours.
- PolyLedger's post-mortem (July 2026, $39 lost): "a backtest on recorded order books estimates the edge of the
  fastest participant, not yours."
- One reply claims BNB windows are easier than BTC / ETH / SOL. Nobody backed it up; our box does not record BNB
  windows on Polymarket. Paper could not settle it anyway.

**Verdict:** no cheap fix. A London box would win back about 45 ms; the buyers ahead of us are 100+ ms ahead even of
a co-located team, and the sellers' cancels beat everyone. Advice to Jan: drop the speed bot, keep the box for the
Kalshi recordings. Don't redo unless Polymarket removes the taker hold or the fee.
