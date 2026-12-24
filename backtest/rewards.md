# Platform reward programs: real cash for us? (27 Nov, re-checked 12 Dec 2026)

Short answer, both times: no. Every program that pays real money either shuts
out non-US accounts (Jan trades from Sweden), needs a signed market-maker
contract, or starts at a trading size thousands of times bigger than ours.

## 12 Dec 2026 re-check: Kalshi's new "Liquidity Hub" (kalshi.com/incentives/coverage)

Jan asked (12 Dec, screenshot of the Rewards page: Fee Rebate "Below Tier 1",
Designated LP "Not enrolled") whether we had read every program. Sources: the
Hub page and kalshi.com/incentives (read 12 Dec), the help pages (Liquidity
Incentive Program, How to Become a Market Maker, Liquidity Provider Program,
Sports Prop Combo Liquidity Incentive), the rule filings (Event Contracts
Taker Rebate Program PDF, Sports Prop Combo program 2 Sep + 2 Nov 2026).

| Program | What it pays | Can Jan get it? | Rough worth to us |
|---|---|---|---|
| **Fee Rebate Program** (new, auto) | 15 / 30 / 50 in 100 of the **taker fees** you paid that month back | Tier 1 needs 2,000,000 "effective volume" a month (each fill adds price x (1 - price) x contracts), only for "self-clearing members", and in each series you must also be 0.5 in 100 of all waiting-order trading and wait more than you take | **$0.** Jan's 18,192 contracts in 30 days, mostly at 90-99c, count about 900 (at 95c each contract adds 0.0475). Tier 1 is about 2,200 times that: roughly 40 million contracts at 95c a month. And our real bots are waiting bids, which pay no fee, so there is almost no fee to give back |
| **Liquidity Incentive Program** (waiting-order rewards) | $1-$1,000 a market a day, 1,043 programs listed on 12 Dec (rain, gas prices, coaches, elections...) | **No.** Help page still says "International, non-U.S. users (ineligible for rewards)" | $0 (and even for a US account the $1-per-program floor and 100+ contract target size kill it, see 27 Nov below) |
| **Market Maker Program** | Lower fees, bigger position limits | Only after Kalshi reviews your money, trading record and business, and you sign a market-maker agreement with quoting duties on both sides | $0 for us. Our waiting bids already pay no fee on the crypto, fx/metals, oil and weather rounds |
| **Designated LP Program** (fixed pay) | A fixed sum per period for keeping quotes up in a series | Needs the market-maker agreement first, then you bid in an auction (email auctions@kalshi.com) | $0 for us. Interesting fact: the slots run to 31 Dec 2026 and sit exactly on our markets: crypto 15-minute (2 paid firms), crypto hourly/daily (1), commodities 15-minute (1), hourly commodities, hourly weather (1), indices 15-minute (1), WTI (2). So the people quoting against our bids are paid pros |
| **Sports Prop Combo Liquidity Incentive** (the "highlighted" one) | 25 in 100 of the fees Kalshi takes on combos with player-prop legs, shared among the waiting-order traders of those prop legs | Open to all members, no sign-up (the filing does not exclude non-US). Ends 1 Jan 2027 | $0 for us: none of our bots trades player props; our props dig (24 Nov) lost money on both sides; API trading of Sports needs a location attestation; three weeks left |
| Temporary Perpetual Fee Rebate, Perpetuals Fee Consideration | Fee discounts on Kalshi's perps (Invest page) | Margin self-clearing members; perps were dropped on 3 Dec (`backtest/kperps.md`), Sweden unclear | $0 |
| Block Trade, Sportsbook Hedging, Insurance Hedging rebates | Fee rebates for institutions | Institutions only | $0 |
| FCM Perpetuals Rebate | Rebates for brokers | Brokers only | $0 |

What "Below Tier 1" and "Not enrolled" on Jan's screen mean: nothing is wrong
with the account. Every account starts there.

Ceiling (rough guess): $0 a day from any of these, at any bot size we can
afford. Money needed: n/a. Where it stops growing: n/a. Bad day: n/a.

Re-check only if Kalshi opens its waiting-order rewards to non-US accounts, or
drops the Fee Rebate tier 1 to something near 10,000 a month.

---

## 27 Nov 2026 check (first look)

Sources: Kalshi help center (Liquidity Incentive Program, APY on Kalshi,
Referral FAQ, Where to find rewards), Kalshi's CFTC filings (Liquidity Incentive
Program updates 15 Jul / 30 Jul / 14 Oct 2026, Volume Incentive Program
termination 28 Sep 2026), Kalshi's public `GET /trade-api/v2/incentive_programs`
(no key), Polymarket docs (Maker Rebates, Fee and rebate changes 20 Nov 2026,
Referral Program), Polymarket US refer-a-friend FAQ.
### Kalshi

| Program | What it pays | Can Jan get it? |
|---|---|---|
| Liquidity incentive (waiting orders) | $1-$1,000 a market a day, split by size and nearness to the top of the book, snapshot every second, ends 1 Jan 2027 | **No.** Help page: "International, non-U.S. users (ineligible for rewards)" |
| Volume incentive | share of a pool by traded volume | **No.** Terminated 13 Oct 2026 |
| Interest (APY) | 3.5 a year on cash + positions, $250 average balance | **No.** US and territories only |
| Referral / sign-up bonus | varies | **No.** US users only |

**Would the real bot qualify if it were a US account?** Still about $0:
- A snapshot only counts if 100+ (up to 20,000) contracts wait on *both* sides
  (the "target size"), and the pool is shared by everyone in that depth.
- Our bid is $4 (about 4 contracts at 95c) up to $40 (about 42). With a common
  target of 300 contracts and a $20 pool, our share is roughly 4/300 to 42/300
  of $20 = about 25c to $2.80 per program, and **any program paying under $1
  is not paid** (the $1 floor is per program, not per day).
- In 4,308 programs from Kalshi's public list (3 Sep - 14 Oct 2026) none was on
  KXBTC15M / KXETH15M / KXSOL15M or the other coin windows the bot uses (only
  `KXCRYPTOLEAD15M` and a few metals 15-minute series). The current rewards page
  shows the big pools on long-dated markets (NVIDIA CEO $18,000, GTA VI score
  $17,730, gas prices $8,625), not crypto windows.
- So: $0 a month at $4 bids, $0 at $40 bids. Rough guess, but the eligibility
  line alone settles it.

### Polymarket (changed 20 Nov 2026, 23:59 UTC)

| Program | What it pays | Can Jan get it? |
|---|---|---|
| Maker (seller) rebate, new tiers | 3-15 in 100 of the fees your filled waiting orders generate | **No.** Starts at $200,000 of 30-day maker "weighted volume" (shares x p x (1-p)). A $2 bet at 50c adds 50c of it, so about 400,000 such bets a month. Our real bots are mostly instant buyers anyway |
| Taker (buyer) rebate | 10-60 in 100 of your fees back | **No.** Same $200,000 floor; the old small Bronze/Silver tiers were removed |
| One-time level-up bonuses | $10-$25,000 | **Gone** since 20 Nov |
| Referral | 10 in 100 of a friend's net fees for their first 30 days | Needs $10,000 lifetime trading first; the friend gets nothing. Not a money source |
| Polymarket US $25 credit | $25 trading credit on a $10 deposit | **No.** US exchange only |
| Liquidity rewards (quote near the middle) | daily pools | Already measured 8-12 Nov: about $8 in total on the 5 maker tracks, eaten by pick-off losses |
| Holding rewards | $3.25 a year per $100 | Already known; only long-dated markets. On the ~$60 bank: under $2 a year |

### Ceiling (rough guess)
- Most it can make a day: $0 (Kalshi, not eligible), a few cents (Polymarket holding rewards).
- Money needed: n/a.
- Where it stops growing: n/a.
- Bad day: n/a.

Dropped. Re-check only if Kalshi opens its liquidity rewards or interest to
non-US accounts (watch its help page / notices), or Polymarket brings back a
small-account tier.
