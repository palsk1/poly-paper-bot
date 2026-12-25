# Jon Becker's free trade dataset: does it add history we lack? (18 Dec 2026)

Jan asked: "does this help us? https://github.com/Jon-Becker/prediction-market-analysis". The repo (MIT, honest,
nothing for sale) points to one 36 GB file of past Kalshi and Polymarket trades. We used it as data only (none of
its code was run): `outside/pmadata.py scan` (probe `out_pmadata_scan`) streamed the whole file once on GitHub
Actions and counted what is inside. Summary saved as `bt_cache/out_pmadata/scan.json` in the price store.

## Short answer: no, not for anything we run today

The data is **frozen about a year ago**, and the markets our bots use didn't exist then.

| Part | What it holds | Ends |
|---|---|---|
| Kalshi markets | 5,562 series, fetched 24 Nov 2025 | 25 Nov 2025 |
| Kalshi trades | 72 million trades, June 2021 to 25 Nov 2025 (only markets with 100+ contracts) | 25 Nov 2025 |
| Polymarket markets | 408,863 markets, list fetched 3 Feb 2026 | 3 Feb 2026 |
| Polymarket fills | 407 million fills read from the Polygon chain, Sep 2020 to Jan 2026 | about 25 Jan 2026 |

What that means for each thing we run or test:

- **Kalshi 15-minute crypto (the real bot), fx / metals / oil / gas / S&P 15-minute rounds, hourly temperature
  rounds:** not in it at all. No series ending in 15M and no KXTEMP series exist in its market list. They started
  after Nov 2025. So it has no older days of these rounds for us.
- **Kalshi daily temperature highs (KXHIGHNY, CHI, MIA, AUS, DEN, LAX, PHIL):** Oct 2024 to Nov 2025, about 3.6
  million trades. But a re-test of the weather card needs Kalshi's per-thermometer temperature number, which is not
  in the file and which Kalshi only keeps for about 44 days. Daily highs vs forecasts were already tested and dropped
  (10 Nov, `wxcast.py`). Saved anyway (`ktr_KXHIGH*.parquet`).
- **Kalshi hourly crypto (KXBTCD, KXETHD, KXXRPD):** Oct 2024 to Nov 2025, 5 million trades. That idea was dropped
  on 23-24 Nov (`khourly.py`); older trades don't change why (1c steps, nobody sells at 99c). Saved
  (`ktr_KXBTCD.parquet` etc.).
- **Polymarket Bitcoin 5-minute windows (candidate #20, `btc5_seller`):** 11,444 windows, 18 Dec 2025 to 26 Jan
  2026, fills only (no offers, no order book). This is the one new piece: about 40 days a year before our speed box
  started. A seller replay on fills alone would be rough (we can't see who was first in line, and the fees and the
  crowd were different then), so it was not run. Jan's call.
- **Sports (candidate #21, `sport_bid`):** Kalshi game trades to Nov 2025 and Polymarket fills to Jan 2026 overlap
  for Oct-Nov 2025. But the rule needs Kalshi's middle price minute by minute, which our own fetcher (`xsport.py`)
  already reads from Kalshi; the file adds nothing we can't get there.
- **Everything else in it** (every Kalshi and Polymarket trade one by one) comes from the same public sources our
  tools already read (Kalshi `/markets/trades`, Polymarket fills). It's a time saver for questions about 2024-2025,
  not new information.

## Things worth knowing about the file

- The download host (s3.jbecker.dev) drops long downloads: the first run died after 17 minutes with an HTTP/2
  error. `pmadata.py` now reconnects and carries on from the byte it reached. A whole pass takes about 45 minutes.
- It is full of macOS "._" shadow files that hold no data (skipped).
- Polymarket fill files are named by row count, not block number; the blocks table turns blocks into dates.
