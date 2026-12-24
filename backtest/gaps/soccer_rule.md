# Soccer in play: the two rules, written before the sealed games were scored (24 Dec 2026)

Sealed: every game that kicked off from 1 Sep 2026 on (newest third, `soccer_look.cut`). Choosing was done on games
from 9 Aug 2025 to 31 Aug 2026. The first helper's code leaves the sealed games out by default; no saved sign it opened them.
Both rules use Kalshi's match winner markets (home / away / tie), every league with candles and ESPN times.

**Shared parts.** Once a clock minute, from second-half minute 20 up to (not including) minute 45 of the second half,
real time since the restart (so about minute 65 to 90, no added time). Score and red cards = ESPN stamp plus 60 seconds.
Goal model (`soccer_late.rows`): goal rates from the last prices before kick-off, times the share of goals normally still to
come at that minute, times a factor for being ahead / level / behind (both fitted on the older games only), red cards 0.65 / 1.3.
Gap = model chance in cents minus the best bid. Skip when the best bid is 4c or more under its highest of the last 10 minutes.
Bid 1c in front of the best bid when there is room, else join it. It stands one minute (3 s after the look). Fills: contracts really
sold into bids at our price or lower (in front) or only lower (joined). Up to $50 a game, one market and side a game, biggest
gap first, held to the result. Waiting fee where the series has one.

- **Rule T (main):** only No on the team that is behind ("the trailing team does not win"). Best bid 80c up to under 98c. Gap 2.5c or more.
- **Rule M (second):** any side of a home or away market (never the tie market). Best bid 85c up to under 98c. Gap 4c or more.

Versions tried before writing this: about 420 (goal cells, draw by minute, late cells, gap bands, minutes, sides).
Older games at $25: T +$2.87 per $100 on 752 games, M +$3.59 on 698.
Run once: `python3 gaps/soccer_tape.py final`. Pass mark: backtest/gaps/README.md, a to f, each rule on its own.
