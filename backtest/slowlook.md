# Would slower checks have saved the bad days? (18 Dec 2026)

Jan: "Check if longer time between checks would have made these 2 past bad crypto and fx days better or worse:
losses vs increased wins". Script `slowlook.py` (PAPER ONLY, no key).

**Short answer: on the bad days, yes. Over normal weeks, no: slower checks give up more winners than the losses they dodge.
No change to the real bots.**

How: both real bots look every 15 s and bid once a window, at the first look where their rule passes. The replay runs the
same loop with a look every 15 s, 30 s, 1 min, 2 min and 5 min (12 random starting seconds each, averaged), $5 bids,
filled only by contracts really sold at or under our price (whole Kalshi trade lists).
Crypto: speed box books and Binance by the second (`kfirst.replay`). FX: Kalshi's own number by the second, the book from
1-minute candles (up to a minute old, so 15 s vs 1 min is rough there), currency pairs only (gold and silver did not
download in time).

## The bad days ($5 bids, per day)

| Bot / day | every 15 s (now) | every 1 min | every 2 min | every 5 min |
|---|---|---|---|---|
| Crypto 12 Dec | -$1.30 (2.0 lost) | -$1.17 (1.4) | **+$2.82** (0.1) | +$0.46 (0.2) |
| Crypto 14 Dec | -$7.86 (2.9 lost) | +$0.74 (0.6) | +$0.24 (0.5) | +$0.41 (0.1) |
| Crypto 13 + 15 Dec (good days) | +$12.96 | +$8.03 | +$5.86 | +$2.62 |
| FX pairs 14 Dec | -$4.20 (2.2 lost) | -$2.92 (1.5) | -$0.05 (0.6) | -$0.65 (0.4) |
| FX pairs 15 Dec | -$6.18 (2.4 lost) | -$0.64 (0.9) | -$0.25 (0.6) | +$1.04 (0.0) |
| FX pairs 18 Dec | -$7.07 (2.2 lost) | -$3.12 (1.2) | -$0.87 (0.5) | -$1.30 (0.4) |
| FX pairs 16 + 17 Dec (good days) | +$5.11 | +$4.75 | +$2.82 | +$1.32 |

Why: many losing bids cleared the safety bar for only a few seconds before the price turned. A slow loop often looks
past them. It also looks past winners: at 2 minutes it buys about 60 of every 100 winning windows.

## History the bad days never saw

| | every 15 s | every 30 s | every 1 min | every 2 min | every 5 min |
|---|---|---|---|---|---|
| FX pairs 24 Sep-10 Dec (67 days) | **+$181** (55 lost) | +$161 (49) | +$168 (33) | +$130 (23) | +$73 (9) |
| Crypto 25 Nov-2 Dec (`backtest/kfirst.md`, 20 s instead of 15 s), a day | **+$3.65** (2.7 lost) | | +$2.86 (1.5) | | +$1.10 (0.3) |

FX: 2 min minus 15 s = -76c a day, luck range -$1.42 to -10c (worse). 1 min minus 15 s = -19c a day, luck range -65c
to +28c: about the same money with 4 in 10 fewer losses (found after a bad week: a hunch, a paper twin would test it).

Whole week 11/12-18 Dec (all days, no day pause): crypto 15 s -$9.08, 2 min +$0.59; FX pairs 15 s -$15.83, 2 min +$0.62.
The replay is not the real bot exactly (no money cap, the speed box misses some hours on 16-18 Dec).

Run: `python3 store.py pull bt_cache/nf/kfirst bt_cache/nf/k15x`, `python3 kfirst.py extract <speed files>`, then
`SLOW_PART=fx python3 slowlook.py` / `SLOW_PART=crypto python3 slowlook.py` (`SLOW_FROM=YYYY-MM-DD` for older days).
Trap: `tape_KXBTC15M.json.gz` is ~350 MB and `kfirst.load()` runs out of memory at 16 GB; read it with `ijson` and keep
only the days you need.
