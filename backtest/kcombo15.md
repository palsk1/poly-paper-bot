# Selling Kalshi's crypto-only combos (11 Dec 2026)

Research only. Data already in the price store, no key, no orders. Tool `kcombo15.py`. Jan's question: a combo "XRP up 97c + DOGE up 93c" pays $10.70 for $10, while 97 x 93 says about $11.08. Can we be the seller and keep that 38c?

## The short answer

**No. Dropped, no track.**

1. **The 38c isn't really there.** Multiplying the legs assumes the coins move on their own. They don't: inside one 15-minute round the coins pull together (fitted pull 0.6 with 1-3 minutes left, 0.75 earlier). Two 90c+ sides going the same way both won 95 times in 100 with 4-7 minutes left, while 93 x 97 style math said 93. So a combo of two "sure" legs is worth more than the legs multiplied. Jan's example is fairly worth about $11.02 back per $10 with 1-3 minutes left, $10.85 with 4-7 minutes left, and $10.64 with 8+ minutes left (then the seller was too cheap). He was offered $10.70. So the seller kept between 29c and nothing, not 38c, before its own fee (about 2c on that ticket).
2. **The real sellers make nothing on these.** 5,187 crypto-only combo sales in 28 days of samples (23 Oct-19 Nov). Buyers paid $100 and got $100.61 back. The sellers lost $2.57 per $100 of tickets after their fee ("Behind, but could be bad luck"). Jan's kind (2-3 legs, every leg 90c+): 63 sales, the seller won only 5 and lost $2.56 per $100 of tickets. Small sales that fit a $300 bank (seller risks $30 or less): 2,705 sales, -$0.46 per $100 of tickets. A flat zero.
3. **Our own price can't beat them either.** We priced every combo with the pull and offered fair + 1c, 2c, 3c or 5c, getting only the sales where we were cheaper than the real seller. At +1c to +3c every version lost (-$0.79 to -$3.43 per $100 at risk). At +5c it was ahead (+$4.25 per $100 at risk, both halves ahead, "Ahead, but could be luck"), but reading the bets one by one: 10 big tickets ($124-$2,341 at risk each) made $1,837 of the $1,875. Without them: +$38 on $34,789. Same lesson as the 22 Nov combo dig: a few big buyers had a bad fortnight.
4. **It needs a key and quote-sending code.** Kalshi sends every combo request to sellers through its API. Even listening needs a logged-in key. A combo counts as a "fast market": the seller has 3 seconds to confirm and must quote the whole size asked. So a paper test like our Polymarket combo listener would need Jan's Kalshi key on his server first.

**Ceiling, rough guess:** about $0 a day at any size. Money needed: small (Jan's kind ties up about $1 for 5 minutes, all kinds $27 for 11 minutes in the middle sale). Bet size where it stops: none, it never starts. Bad day: one bad round where 3+ coins flip at once (in 234 of 13,221 rounds, 3 or more 80c+ sides lost together, 3 minutes before the close) costs the seller the whole stack of open combos in that round.

**Volume is not the problem.** Kalshi sells roughly 120,000 crypto-only combos a day (rough count from the sample), 6 in 100 of all combos.

## How the coins move together

The table below is from 142 days of all 7 coins' 15-minute rounds (`bt_cache/kc`). "Fair with the pull" is our model, one pull number per stretch of minutes. It is close for "same way" pairs, a bit low for very sure pairs far from the close. Two sides that need the coins to go opposite ways are worth a bit less than the legs multiplied, the same way more.

<!-- tables -->

## Do the coins move together? (142 days of rounds)

Data: 13,460 rounds of 15 minutes over 142 days, 7 coins (BTC, ETH, SOL, XRP, DOGE, BNB, HYPE), the middle of bid and ask at the end of each minute.

### Two likely sides in the same round: how often do both win?

| both legs priced | the two coins must go | stretch | pairs | legs multiplied | both really won | fair with the pull | $100 bought at legs multiplied paid back |
|---|---|---|---|---|---|---|---|
| 90c+ | the same way | 1-3 min left | 277,797 | 96.5c | 97.0c | 96.8c | $100.56 |
| 90c+ | the same way | 4-7 min left | 255,429 | 93.2c | 95.2c | 94.3c | $102.18 |
| 90c+ | the same way | 8-15 min left | 62,090 | 89.5c | 93.3c | 91.5c | $104.22 |
| 90c+ | opposite ways | 1-3 min left | 42,739 | 94.6c | 95.1c | 94.6c | $100.52 |
| 90c+ | opposite ways | 4-7 min left | 6,064 | 89.9c | 91.2c | 89.6c | $101.45 |
| 80-90c | the same way | 1-3 min left | 7,289 | 73.0c | 78.4c | 77.2c | $107.49 |
| 80-90c | the same way | 4-7 min left | 43,397 | 72.8c | 79.4c | 78.7c | $109.12 |
| 80-90c | the same way | 8-15 min left | 62,682 | 72.4c | 80.0c | 78.4c | $110.61 |
| 80-90c | opposite ways | 1-3 min left | 3,921 | 72.7c | 72.3c | 70.7c | $99.42 |
| 80-90c | opposite ways | 4-7 min left | 7,109 | 72.0c | 72.7c | 69.7c | $100.94 |
| 80-90c | opposite ways | 8-15 min left | 1,688 | 71.0c | 74.1c | 68.6c | $104.28 |
| 60-80c | the same way | 1-3 min left | 10,379 | 49.7c | 59.6c | 57.6c | $119.77 |
| 60-80c | the same way | 4-7 min left | 73,143 | 49.7c | 60.2c | 60.1c | $121.16 |
| 60-80c | the same way | 8-15 min left | 165,354 | 49.3c | 59.6c | 59.9c | $121.00 |
| 60-80c | opposite ways | 1-3 min left | 8,757 | 49.3c | 44.3c | 42.8c | $89.83 |
| 60-80c | opposite ways | 4-7 min left | 38,779 | 48.3c | 43.6c | 40.1c | $90.19 |
| 60-80c | opposite ways | 8-15 min left | 41,803 | 46.5c | 42.1c | 37.8c | $90.55 |

### Bad rounds: how many likely sides (80c+, 3 minutes left) lose in the same round

| likely sides that lost | rounds |
|---|---|
| 0 | 11,111 |
| 1 | 1,484 |
| 2 | 392 |
| 3 | 148 |
| 4 | 61 |
| 5 | 18 |
| 6 | 6 |
| 7 | 1 |

The pull between coins (rho, 0 = they move on their own, 1 = in lockstep), fitted on pairs of 60c+ sides: 1-3 min left 0.60, 4-7 min left 0.75, 8-15 min left 0.75

## The crypto-only combo trades (28 days, 23 Oct-19 Nov)

Sampled: 17,825 seconds of Kalshi's whole trade list (5.0 hours) over 28 days. In them: 5,745 crypto-only combo trades we can score (5,187 where the asker bought the combo). Our sample kept a random 99,475 of the 474,068 combos traded in those seconds, so Kalshi sells roughly 119,819 crypto-only combos a day (a rough count).

### Is the price fair? (asker bought the combo)

| buyer's price | trades | buyer paid | legs multiplied | fair with the pull | combos really paid back |
|---|---|---|---|---|---|
| under 5c | 1,767 | $100 | $150.07 | $94.73 | $80.98 |
| 5-20c | 1,399 | $100 | $64.65 | $100.05 | $90.57 |
| 20-50c | 1,226 | $100 | $51.77 | $92.53 | $109.69 |
| 50-80c | 648 | $100 | $77.75 | $97.66 | $106.34 |
| 80-90c | 80 | $100 | $90.10 | $96.55 | $97.91 |
| 90c+ | 67 | $100 | $97.57 | $99.76 | $99.29 |
| all | 5,187 | $100 | $77.40 | $96.40 | $100.61 |

### The house's real result, by kind (asker bought the combo, house sold it at the price really paid)

| | trades | house money at risk (middle trade) | house won | house profit | per $100 at risk | per $100 of tickets |
|---|---|---|---|---|---|---|
| every trade | 5,187 | $26.75 | 4,064 of 5,187 | -$1,897.58 | -$0.16 | -$2.57 |
| 2 legs | 1,206 | $15.65 | 878 of 1,206 | $1,276.57 | $0.92 | $6.20 |
| 3-4 legs | 1,440 | $25.04 | 1,120 of 1,440 | -$2,493.77 | -$1.32 | -$11.58 |
| 5-7 legs | 953 | $35.51 | 769 of 953 | $439.01 | $0.13 | $3.33 |
| 8+ legs | 1,588 | $38.60 | 1,297 of 1,588 | -$1,119.39 | -$0.22 | -$6.05 |
| all legs the same way | 2,297 | $11.64 | 1,483 of 2,297 | -$1,437.33 | -$0.86 | -$3.00 |
| legs both ways | 2,890 | $53.99 | 2,581 of 2,890 | -$460.25 | -$0.05 | -$1.78 |
| Jan's kind: 2-3 legs, every leg 90c+ | 63 | $0.74 | 5 of 63 | -$143.82 | -$38.05 | -$2.56 |
| combo price 80c+ | 147 | $1.02 | 24 of 147 | $103.46 | $9.24 | $0.89 |
| combo price 50-80c | 648 | $4.05 | 253 of 648 | -$1,361.47 | -$13.81 | -$7.54 |
| combo price under 50c | 4,392 | $37.67 | 3,787 of 4,392 | -$639.57 | -$0.06 | -$1.45 |
| house risks $30 or less (fits a $300 bank) | 2,705 | $7.16 | 1,809 of 2,705 | -$76.58 | -$0.30 | -$0.46 |
| house risks $5 or less | 1,100 | $1.81 | 619 of 1,100 | $20.67 | $0.93 | $0.69 |
| 1-3 min left (first leg's close) | 244 | $11.72 | 164 of 244 | $48.45 | $0.06 | $0.57 |
| 4-7 min left (first leg's close) | 1,190 | $16.20 | 863 of 1,190 | -$676.59 | -$0.25 | -$3.57 |
| 8-15 min left (first leg's close) | 3,753 | $31.40 | 3,037 of 3,753 | -$1,269.44 | -$0.16 | -$2.73 |

### Price against our fair price: where the house really gets paid extra

Extra = what the buyer paid minus our fair price (with the pull), in cents per $1 the combo can pay.

| | trades | house money at risk (middle trade) | house won | house profit | per $100 at risk | per $100 of tickets |
|---|---|---|---|---|---|---|
| buyer paid 2c+ under fair | 1,190 | $14.73 | 776 of 1,190 | -$6,315.01 | -$7.21 | -$32.21 |
| 0-2c under | 779 | $45.00 | 645 of 779 | -$3,578.30 | -$2.04 | -$32.46 |
| 0-2c over | 1,499 | $92.52 | 1,343 of 1,499 | $2,506.45 | $0.31 | $17.16 |
| 2-5c over | 741 | $21.31 | 579 of 741 | -$80.62 | -$0.13 | -$0.71 |
| 5c+ over | 978 | $10.61 | 721 of 978 | $5,569.91 | $13.80 | $32.33 |

### Our own rule: offer fair price + a margin, win the trade only when that beats the real price

We sell at our own price, so the house gets less than the pro did; trades where our price is above theirs go to them.

| margin | rule | trades | house money at risk (middle trade) | house won | house profit | per $100 at risk | per $100 of tickets |
|---||---|---|---|---|---|---|---|
| +1c | every crypto combo | 2,172 | $18.06 | 1,667 of 2,172 | -$2,810.57 | -$1.66 | -$10.26 |
| +1c | 2-3 legs only | 961 | $13.92 | 705 of 961 | -$1,697.29 | -$2.93 | -$14.32 |
| +1c | combo price 80c+ | 32 | $4.36 | 3 of 32 | -$194.89 | -$93.85 | -$8.11 |
| +2c | every crypto combo | 1,719 | $15.76 | 1,300 of 1,719 | -$871.06 | -$0.79 | -$3.94 |
| +2c | 2-3 legs only | 781 | $12.79 | 564 of 781 | -$1,244.44 | -$3.18 | -$13.02 |
| +2c | combo price 80c+ | 19 | $2.04 | 3 of 19 | -$101.48 | -$86.60 | -$11.23 |
| +3c | every crypto combo | 1,421 | $14.36 | 1,058 of 1,421 | -$1,264.28 | -$1.53 | -$6.38 |
| +3c | 2-3 legs only | 645 | $11.81 | 456 of 645 | -$1,039.73 | -$3.43 | -$11.72 |
| +3c | combo price 80c+ | 13 | $3.95 | 2 of 13 | -$70.73 | -$92.68 | -$11.56 |
| +5c | every crypto combo | 978 | $11.75 | 721 of 978 | $1,875.30 | $4.25 | $13.91 |
| +5c | 2-3 legs only | 471 | $10.48 | 331 of 471 | $660.33 | $3.03 | $9.45 |
| +5c | combo price 80c+ | 6 | $5.47 | 1 of 6 | -$31.63 | -$83.19 | -$7.27 |

Both halves (per $100 at risk, first 14 days / last 14 days): +1c every crypto combo: -$3.68 / $1.11; +1c 2-3 legs only: -$2.85 / -$3.03; +1c combo price 80c+: -$92.68 / -$94.53; +2c every crypto combo: -$2.85 / $2.21; +2c 2-3 legs only: -$3.83 / -$2.50; +2c combo price 80c+: -$89.17 / -$84.15; +3c every crypto combo: -$3.88 / $1.66; +3c 2-3 legs only: -$4.62 / -$2.48; +3c combo price 80c+: -$69.64 / -$103.14; +5c every crypto combo: $5.95 / $2.62; +5c 2-3 legs only: $7.36 / -$0.11; +5c combo price 80c+: -$10.14 / -$103.24

### Money: what one sold combo ties up, and for how long

- every trade: buyer's ticket $3.35 middle, $23.71 for the biggest 1 in 10; house money at risk $6.62 / $26.75 / $112.41 / $908.18 (quarter / middle / three quarters / 1 in 20); locked 11 min middle; 2,705 of 5,187 risk $30 or less.
- combo price 80c+: buyer's ticket $9.92 middle, $198.61 for the biggest 1 in 10; house money at risk $0.21 / $1.02 / $5.87 / $41.70 (quarter / middle / three quarters / 1 in 20); locked 5 min middle; 136 of 147 risk $30 or less.
- 2-3 legs: buyer's ticket $4.61 middle, $24.02 for the biggest 1 in 10; house money at risk $4.62 / $17.78 / $69.70 / $464.65 (quarter / middle / three quarters / 1 in 20); locked 11 min middle; 1,243 of 2,074 risk $30 or less.
## The shared exam

```
=== EXAM: Kalshi crypto-only combos: house at the real price ===
Verdict: Behind, but could be bad luck
Bets: 5187 bets on 307 events over 28 days. Counted as 307 separate bets (bets on the same event count once).
Result: -$0.16 per $100 bet (total -$1897.58 on $1171857.98). Luck range -$0.84 to +$0.52.
Halves: first -$0.48, second +$0.01 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 403 tries. The luckiest of 403 worthless ideas would show about +$1.55 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$1.87. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_house_at_the_real_price", "date": "2026-12-11", "what": "Kalshi crypto-only combos: house at the real price", "tries": 1, "bets": 5187, "groups": 307, "per100": -0.16, "floor100": -1.87, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: house on Jan's kind (2-3 legs, all 90c+) ===
Verdict: Behind, but could be bad luck
Bets: 63 bets on 42 events over 25 days. Counted as 42 separate bets (bets on the same event count once).
Result: -$38.05 per $100 bet (total -$143.82 on $377.97). Luck range -$141.06 to +$64.96.
Halves: first -$103.08, second +$55.06 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 415 tries. The luckiest of 415 worthless ideas would show about +$170.27 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$100.00. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_house_on_jan_s_kind_2_3_legs_all_9", "date": "2026-12-11", "what": "Kalshi crypto-only combos: house on Jan's kind (2-3 legs, all 90c+)", "tries": 12, "bets": 63, "groups": 42, "per100": -38.05, "floor100": -100.0, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 1c, every crypto combo ===
Verdict: Behind, but could be bad luck
Bets: 2172 bets on 289 events over 28 days. Counted as 289 separate bets (bets on the same event count once).
Result: -$1.66 per $100 bet (total -$2810.57 on $168942.99). Luck range -$4.53 to +$1.20.
Halves: first -$2.63, second -$0.38 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 416 tries. The luckiest of 416 worthless ideas would show about +$6.45 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$8.73. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_1c_every_crypto_combo", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 1c, every crypto combo", "tries": 12, "bets": 2172, "groups": 289, "per100": -1.66, "floor100": -8.73, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 1c, 2-3 legs only ===
Verdict: Behind, but could be bad luck
Bets: 961 bets on 259 events over 28 days. Counted as 259 separate bets (bets on the same event count once).
Result: -$2.93 per $100 bet (total -$1697.29 on $57855.23). Luck range -$6.62 to +$0.75.
Halves: first -$2.85, second -$3.03 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 417 tries. The luckiest of 417 worthless ideas would show about +$8.44 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$12.27. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_1c_2_3_legs_only", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 1c, 2-3 legs only", "tries": 12, "bets": 961, "groups": 259, "per100": -2.93, "floor100": -12.27, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 1c, combo price 80c+ ===
Verdict: Losing
Bets: 32 bets on 22 events over 17 days. Counted as 22 separate bets (bets on the same event count once).
Result: -$93.85 per $100 bet (total -$194.89 on $207.66). Luck range -$106.20 to -$81.49.
Halves: first -$96.64, second -$89.74 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 418 tries. The luckiest of 418 worthless ideas would show about +$21.06 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$100.00. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_1c_combo_price_80c", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 1c, combo price 80c+", "tries": 12, "bets": 32, "groups": 22, "per100": -93.85, "floor100": -100.0, "verdict": "Losing", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 2c, every crypto combo ===
Verdict: Behind, but could be bad luck
Bets: 1719 bets on 285 events over 28 days. Counted as 285 separate bets (bets on the same event count once).
Result: -$0.79 per $100 bet (total -$871.06 on $110768.50). Luck range -$4.45 to +$2.88.
Halves: first -$1.40, second +$0.05 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 419 tries. The luckiest of 419 worthless ideas would show about +$8.43 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$10.14. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_2c_every_crypto_combo", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 2c, every crypto combo", "tries": 12, "bets": 1719, "groups": 285, "per100": -0.79, "floor100": -10.14, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 2c, 2-3 legs only ===
Verdict: Behind, but could be bad luck
Bets: 781 bets on 243 events over 28 days. Counted as 243 separate bets (bets on the same event count once).
Result: -$3.18 per $100 bet (total -$1244.44 on $39182.71). Luck range -$8.25 to +$1.90.
Halves: first -$3.49, second -$2.86 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 420 tries. The luckiest of 420 worthless ideas would show about +$11.76 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$16.26. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_2c_2_3_legs_only", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 2c, 2-3 legs only", "tries": 12, "bets": 781, "groups": 243, "per100": -3.18, "floor100": -16.26, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 2c, combo price 80c+ ===
Verdict: Losing
Bets: 19 bets on 14 events over 13 days. Counted as 14 separate bets (bets on the same event count once).
Result: -$86.60 per $100 bet (total -$101.48 on $117.18). Luck range -$110.05 to -$63.16.
Halves: first -$88.66, second -$84.77 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 421 tries. The luckiest of 421 worthless ideas would show about +$35.41 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$100.00. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_2c_combo_price_80c", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 2c, combo price 80c+", "tries": 12, "bets": 19, "groups": 14, "per100": -86.6, "floor100": -100.0, "verdict": "Losing", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 3c, every crypto combo ===
Verdict: Behind, but could be bad luck
Bets: 1421 bets on 273 events over 28 days. Counted as 273 separate bets (bets on the same event count once).
Result: -$1.53 per $100 bet (total -$1264.28 on $82424.62). Luck range -$6.19 to +$3.12.
Halves: first -$1.85, second -$1.14 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 422 tries. The luckiest of 422 worthless ideas would show about +$10.75 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$13.51. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_3c_every_crypto_combo", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 3c, every crypto combo", "tries": 12, "bets": 1421, "groups": 273, "per100": -1.53, "floor100": -13.51, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 3c, 2-3 legs only ===
Verdict: Behind, but could be bad luck
Bets: 645 bets on 223 events over 28 days. Counted as 223 separate bets (bets on the same event count once).
Result: -$3.43 per $100 bet (total -$1039.73 on $30328.39). Luck range -$9.84 to +$2.98.
Halves: first -$4.19, second -$2.84 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 423 tries. The luckiest of 423 worthless ideas would show about +$14.90 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$19.99. Below $0: not proven.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_3c_2_3_legs_only", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 3c, 2-3 legs only", "tries": 12, "bets": 645, "groups": 223, "per100": -3.43, "floor100": -19.99, "verdict": "Behind, but could be bad luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 3c, combo price 80c+ ===
Verdict: Too early to tell
Bets: 13 bets on 9 events over 8 days. Counted as 9 separate bets (bets on the same event count once).
Result: -$92.68 per $100 bet (total -$70.73 on $76.32). Luck range -$113.29 to -$72.07.
Halves: first -$51.86, second -$103.11 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 424 tries. The luckiest of 424 worthless ideas would show about +$27.82 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$100.00. Below $0: not proven.
To prove it: can't say. It isn't ahead once one more disaster is added.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_3c_combo_price_80c", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 3c, combo price 80c+", "tries": 12, "bets": 13, "groups": 9, "per100": -92.68, "floor100": -100.0, "verdict": "Too early to tell", "status": "open", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 5c, every crypto combo ===
Verdict: Ahead, but could be luck
Bets: 978 bets on 241 events over 28 days. Counted as 241 separate bets (bets on the same event count once).
Result: +$4.25 per $100 bet (total +$1875.30 on $44099.09). Luck range -$2.28 to +$10.79.
Halves: first +$6.10, second +$2.35 per $100. Both ahead.
Luck bar: this is 1 of 425 tries. The luckiest of 425 worthless ideas would show about +$15.86 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$13.95. Below $0: not proven.
To prove it: about 16,422 more separate bets like these. At its pace (8.6 separate bets a day) that is around 2032-02-04, after 2027-01-01: too slow for the 1 Jan decision.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_5c_every_crypto_combo", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 5c, every crypto combo", "tries": 12, "bets": 978, "groups": 241, "per100": 4.25, "floor100": -13.95, "verdict": "Ahead, but could be luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 5c, 2-3 legs only ===
Verdict: Ahead, but could be luck
Bets: 471 bets on 190 events over 28 days. Counted as 190 separate bets (bets on the same event count once).
Result: +$3.03 per $100 bet (total +$660.33 on $21798.75). Luck range -$3.17 to +$9.23.
Halves: first +$7.03, second +$0.11 per $100. Both ahead.
Luck bar: this is 1 of 426 tries. The luckiest of 426 worthless ideas would show about +$14.65 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$13.31. Below $0: not proven.
To prove it: about 22,489 more separate bets like these. At its pace (6.8 separate bets a day) that is around 2035-11-19, after 2027-01-01: too slow for the 1 Jan decision.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_5c_2_3_legs_only", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 5c, 2-3 legs only", "tries": 12, "bets": 471, "groups": 190, "per100": 3.03, "floor100": -13.31, "verdict": "Ahead, but could be luck", "status": "dropped", "src": "kcombo15.py"}

=== EXAM: Kalshi crypto-only combos: fair + 5c, combo price 80c+ ===
Verdict: Too early to tell
Bets: 6 bets on 4 events over 4 days. Counted as 4 separate bets (bets on the same event count once).
Result: -$83.19 per $100 bet (total -$31.63 on $38.03). Luck range -$131.53 to -$34.86.
Halves: first +$653.12, second -$103.20 per $100. Not ahead in both: could be one good stretch.
Luck bar: this is 1 of 427 tries. The luckiest of 427 worthless ideas would show about +$50.68 per $100 on this many bets.
Worst case per $100 (one more disaster added, bar raised for all tries): -$100.00. Below $0: not proven.
To prove it: can't say. It isn't ahead once one more disaster is added.
LEDGER ROW {"id": "kalshi_crypto_only_combos_fair_5c_combo_price_80c", "date": "2026-12-11", "what": "Kalshi crypto-only combos: fair + 5c, combo price 80c+", "tries": 12, "bets": 6, "groups": 4, "per100": -83.19, "floor100": -100.0, "verdict": "Too early to tell", "status": "open", "src": "kcombo15.py"}
```

(run took 35 s)
