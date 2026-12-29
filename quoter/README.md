# Paper combo quoter (listen only)

Jan said "go" on 2026-11-11. This is the live paper test of "be the house on Polymarket combos" (`backtest/combos.md`).
It runs on **Jan's own server**, not in GitHub Actions, because Polymarket only sends combo requests to logged-in
quoters.

**Where it runs now (12 Nov 2026):** AWS Lightsail instance "Ubuntu-1", region **Stockholm (eu-north-1)**, the $12
plan (2 GB), on the AWS free plan (no charges until the free plan ends 11 May 2027). Live since 11 Nov 12:17 UTC. The
first box ("quoter", $5, 512 MB) ran out of CPU the same day and was replaced from a snapshot. The free plan locks the
region to Stockholm, and that's fine: about 30 ms to Polymarket in London against a 0.4 s quote window. Only Jan can
log in; Claude has no access to the server.

**What it does:** listens to every combo request, prices it from the live books of its legs (legs multiplied, middle
price), and writes down what we *would* have quoted under each rule. When the trade happens, Polymarket tells every
quoter the winning price. If our quote was cheaper, we'd have got that bet. When the games end, `combos.py qscore`
works out what those bets would have paid.

**Only sold requests are written (15 Nov fix).** About 100 requests a second arrive. Written in full they filled the
400 MB day file by about 02:00 UTC, and from then on that day's requests were dropped: 11-15 Nov only scored parlays
sold 00:00-02:20 UTC (01:00-03:20 Stockholm). Now each priced request waits in memory for 10 minutes and is written
only if its trade arrives (trades come 6-50 s after the request). Restart the server to pick it up (see below).

**What it never does:** send a quote, sign anything, or move money. There's no code for it. It doesn't hold a private
key. It only has an API login, which can't move money by itself.

## Back on, on its own box (25 Nov 2026)

**Now (since 28 Nov): the $24 box "combo-check-24plan" in Stockholm.** The first $12 box "combo-check" ran out of CPU
allowance on 27 Nov and was deleted. Check it is alive: `state/quoter.json` `last_seen`, or the newest file in the
release `quoter-data`.

Jan put the combo house on hold on 22 Nov and the old box now runs the real bots. On 25 Nov Jan asked what more
testing would help (`backtest/combo_money.md`): more days, and a "last look" check. So the listener goes back on, on a
**new $12 box of its own** (paid from AWS credit), so the real bots aren't slowed down. Same setup as below
(steps 1-5), with a fresh empty wallet from `make_creds.py new`. London (eu-west-2) if the create screen allows it,
else Stockholm. Still listen only: no key, no quotes, no money.

**Last-look check (new 25 Nov):** when a sale is heard, the listener reads its legs' books again and writes an
`after` line with their middle prices. A new house has no last look (only makers with about $2,500 of combo volume
get one), so it is bound even if the legs moved while the buyer took his 10 seconds. `python3 combos.py stale`
splits our would-be sales into "stale" (legs multiplied after the sale above our quote: a pro with last look would
have said no) and the rest, with the house result for each.

**Price paths (new 3 Dec, Jan: "I want best possible data"):** a quoter may cancel a quote before the buyer accepts.
To see how many stale sales such a pull would catch, the listener now keeps reading the legs of freshly priced
requests about once a second for 15 s (one extra `/books` call a second, `WATCH_CALLS=0` in `~/.quoter.env` turns it
off) and writes each sold parlay's leg prices from our quote to the sale into its `after` line (`path`). These reads
never touch the prices we would have quoted. Score: `python3 combolosses.py pull` (probe `cl_fetch`, then `cl_pull`).
Needs one restart after the merge: `sudo systemctl restart quoter`.

## Ask-only parlay test (25 Dec 2026, `asker.py`)

Jan: "Ja bygg det". A second small service on the same box, `asker`. It asks what a parlay costs and what a pro pays for the same
parlay, writes both down and buys nothing (`backtest/combomiss.md`, pass rule in `backtest/combomiss_prereg.md`). No code in it
signs an order. It needs an API login of an ordinary Polymarket account (Polymarket refuses the listener's empty wallet here).
The private key is typed hidden, on the server only, once, and not saved.

Start (Jan, on the box "combo-check-24plan", after the merge):
`cd ~/poly-paper-bot && git fetch -q --depth 1 origin main && git reset -q --hard FETCH_HEAD && bash quoter/asker_setup.sh`
It asks for the key, the wallet address and how you log in, asks for one price, and only starts the service if that worked.
Stop: `sudo systemctl disable --now asker`. It stops asking by itself after 8 days. Answers go hourly to the release `asker-data`;
`python3 quoter/asker.py score` prints the result.

## Rules written down before the first request (PROTOCOL.md 5c)

| Rule | What we'd quote | Which requests |
|---|---|---|
| `main` | legs x 1.05 | 2-4 legs, no two legs from the same game, every leg book 10c wide or less |
| `m3` | legs x 1.03 | same |
| `all5` | legs x 1.05 | any number of legs, same-game allowed (for comparison) |

Only requests where users buy the parlay. We skip legs that are already decided (98.5c+ or 1.5c-).

## Setup (Jan, about 15 minutes)

1. AWS Lightsail, region **Stockholm (eu-north-1)** (the free plan allows only that), Linux, OS only, **Ubuntu 24.04**,
   the **$12** plan (2 GB; the $5 plan runs out of CPU).
2. Open it with "Connect using SSH" (a black window in your browser). Paste:
   `curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/quoter/setup.sh | bash`
3. Make the login: `~/qenv/bin/python ~/poly-paper-bot/quoter/make_creds.py new`
   (`new` = a fresh empty wallet just for listening. Recommended. Your own Polymarket account stays out of it.)
4. Optional, so results reach the repo: make a GitHub fine-grained token (only this repo, Contents read and write),
   then `echo GITHUB_TOKEN=github_pat_... >> ~/.quoter.env`. Without it, the logs stay on the server.
5. Start it: `sudo systemctl enable --now quoter`. Watch it: `journalctl -u quoter -f` (Ctrl+C stops watching, not the bot).

The first thing to look for is the `auth:` line and then whether requests arrive. If the login works but nothing
comes in for an hour, Polymarket doesn't send requests to quoters that never quote. (Answered 11 Nov: they do send
them, several a second.)

Updating: `sudo systemctl restart quoter` (it pulls the latest code on start).

**Stuck on "start-pre operation timed out" (28 Nov 2026):** a box made from an old snapshot has days of the paper
bot's 5-minute state commits to download, and the old setup gave the start-up `git pull` only systemd's 90 s, so it
was cut off and retried forever. Fix once by hand: `sudo systemctl stop quoter`, `cd ~/poly-paper-bot && git pull`
(wait for the prompt), `sudo systemctl start quoter`. Setups from 28 Nov on give the pull 10 min and start anyway if it
fails. To give an older box the new limit, re-run the `setup.sh` curl line (safe to repeat; it keeps the login and settings file), then
`sudo systemctl restart quoter`; for the speed box, `bash ~/poly-paper-bot/quoter/speed_setup.sh`.
Stopping for good: `sudo systemctl disable --now quoter`, then delete the server in Lightsail so it stops billing.

## Files

- `quoter.py` - the listener (`run`, `selftest`, `catalog`)
- `make_creds.py` - makes the API login, run once on the server
- `setup.sh` - installs everything and the always-on service
- Logs: `~/quoter-data/quoter-YYYYMMDD.jsonl`, uploaded hourly to the release `quoter-data`
- Scoring: probe `cmb_qscore` (or `python3 combos.py qscore`), offline check `python3 combos.py qtest`

## Speed check (17 Nov 2026, listen only)

Jan: "just to learn, we aren't committing any money yet." A second service, `speedcheck`, runs next to the quoter.
It reads only public feeds: Bitcoin's price from Binance and Coinbase, Chainlink's Bitcoin price through Polymarket's
live feed (what the windows settle on), and the live sell and buy offers of Polymarket's "Bitcoin Up or Down"
5-minute windows. It needs no login and has no code that can place an order. Question: after Bitcoin jumps, how long
do old-price sell offers stay up, counted from when this server hears the jump? Background: `backtest/wallet5m.md`.

Install (Jan, 2 minutes, once): open the server with "Connect using SSH" and paste
`cd ~/poly-paper-bot && git pull && bash quoter/speed_setup.sh`.
Watch: `journalctl -u speedcheck -f`. Stop for good: `sudo systemctl disable --now speedcheck`.
Logs: `~/speed-data/speed-YYYYMMDD.jsonl` (7 days kept), uploaded hourly to the release `speed-data` with the same
GITHUB_TOKEN as the quoter. Score: `gh release download speed-data -p '*.gz'` then
`python3 quoter/speedcheck.py score speed-*.jsonl.gz`. Offline check: `python3 quoter/speedcheck.py selftest`.

## The box updates itself (3 Dec)

Jan asked for a restart from the phone. The listening boxes have no phone channel, so instead they look after
themselves: `quoter/autoupdate.py`, every 10 minutes, checks GitHub for new code under `quoter/`, tests it in a
side folder first, switches, restarts the listeners that are switched on (`quoter`, `speedcheck`, `copywatch`), and goes back
to the old code if one is not running 90 seconds later. Commits that touch nothing under `quoter/` never restart
anything. It also removes the `git pull` from the services' start (the cause of the 28 Nov and 1-2 Dec silences).

Turn it on once per listening box (not on the real-money box, which has `live/autoupdate.py`):

    curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/quoter/autoupdate_setup.sh | bash

What it did last: `~/qenv/bin/python ~/poly-paper-bot/quoter/autoupdate.py status`, or
`journalctl -u quoter-update -n 20 --no-pager`. Turn it off: `sudo systemctl disable --now quoter-update.timer`.

## Fast copy test (24 Dec 2026)

A third service, `copywatch`, on the combo box next to the combo listener: `quoter/copywatch.py` hears every fill of one
wallet (ZaiZoiBele) from free public Polygon nodes and writes down the offers left afterwards. No key, no orders.
Set up with one line: `curl -fsSL https://raw.githubusercontent.com/palsk1/poly-paper-bot/main/quoter/copy_setup.sh | bash`.
Watch: `journalctl -u copywatch -f`. Stop for good: `sudo systemctl disable --now copywatch`. Logs: `~/copy-data`, and
every half hour the release `copy-data`. Scored once a day by `copyscore.py`.
