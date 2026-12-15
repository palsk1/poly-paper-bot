"""Jan's private real-money page (3 Dec, private-repo move): the same numbers as the dashboard's "Real money" block,
written as README.md of the private log repo palsk1/poly-live-logs, so Jan reads it in the GitHub app (signed in)
and nobody else can.

    python3 livepage.py          # build the page; push it when LIVE_LOG_TOKEN is set, else print it
    python3 livepage.py print    # print only

pages.yml runs it after every dashboard build. It writes only when a number changed (the time line aside), so the
private repo gets a commit at most every bot upload (~15 min), not every 5 minutes. Read-only on the bots: it uses
dashboard.live_rows, which reads the bots' own notebooks.
"""
import base64
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

import dashboard
import livelogs

try:
    from zoneinfo import ZoneInfo
    SE = ZoneInfo("Europe/Stockholm")
except Exception:          # no time zone data: show UTC
    SE = dt.timezone.utc
PATH = "README.md"
# Jan, 11 Dec: "i want to see only fx metals and the crypto one". The stopped Polymarket bots (soccer draws, Bitcoin
# 5-minute) keep their logs in the repo's release, they are just not on the page any more.
PAGE_BOTS = {"kalshi": "Crypto", "kfx": "FX metals"}
STAMP = "<!-- updated -->"


def se(t):
    """'2026-12-03T16:40' (UTC) -> '3 Dec 17:40' Stockholm time."""
    try:
        x = dt.datetime.fromisoformat(str(t)[:16]).replace(tzinfo=dt.timezone.utc).astimezone(SE)
        return f"{x.day} {x.strftime('%b %H:%M')}"
    except Exception:
        return str(t or "")[:16]


def money(x, sign=True):
    if x is None:
        return "-"
    return (f"{'+' if x > 0 else '-' if x < 0 else ''}${abs(x):,.2f}") if sign else f"${x:,.2f}"


def cmoney(x):
    """Jan, 3 Dec ("can't you make profit text green"): GitHub pages can't color text, so a green or red dot."""
    if x is None:
        return "-"
    return ("🟢 " if x > 0 else "🔴 " if x < 0 else "⚪ ") + money(x)


def diffline(label, x):
    """A line for the ```diff box at the top: GitHub paints '+' lines green and '-' lines red."""
    return f"{'+' if (x or 0) > 0 else '-' if (x or 0) < 0 else ' '} {label}: {money(x)}"


CHARTS = {}            # repo path -> PNG bytes (or SVG text), filled by chart(), pushed next to the README


def chart(b, points=200):
    """Jan, 3 Dec ("can't add a chart can u?"): P&L since the start as a line chart. A ```mermaid chart showed as
    plain text on Jan's phone, so it is a small SVG picture file in the private repo (charts/<bot>.svg), which GitHub
    shows everywhere. Green line when the bot is up, red when down; dashed line = $0."""
    cv = [c for c in (b.get("curve") or []) if c and c[1] is not None]
    if len(cv) < 3:
        return []
    if len(cv) > points:
        step = (len(cv) - 1) / (points - 1)
        cv = [cv[round(i * step)] for i in range(points)]
    ys = [float(y) for _, y in cv]
    def ts(t):
        try:
            return dt.datetime.fromisoformat(str(t)[:16]).timestamp()
        except Exception:
            return None
    xs = [ts(t) for t, _ in cv]
    if None in xs or xs[-1] <= xs[0]:
        xs = list(range(len(ys)))                       # no usable times: spread the steps evenly
    lo, hi = min(ys + [0.0]), max(ys + [0.0])
    if hi - lo < 1:
        hi, lo = hi + 0.5, lo - 0.5
    W, H, L, R, T, B = 640, 260, 64, 16, 28, 34
    def px(i):
        return L + (W - L - R) * (xs[i] - xs[0]) / (xs[-1] - xs[0])
    def py(y):
        return T + (H - T - B) * (hi - y) / (hi - lo)
    col = "#1a9e3f" if ys[-1] >= 0 else "#d0312d"
    pts = " ".join(f"{px(i):.1f},{py(y):.1f}" for i, y in enumerate(ys))
    fill = f"{px(0):.1f},{py(0):.1f} {pts} {px(len(ys) - 1):.1f},{py(0):.1f}"
    def lab(t):
        d = se(t).split(" ")
        return f"{d[0]} {d[1]}" if len(d) > 1 else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif">
<rect width="{W}" height="{H}" fill="#ffffff"/>
<text x="{L}" y="18" font-size="14" fill="#222">{b['label'].replace('&', 'and')}: P&amp;L since the start</text>
<polygon points="{fill}" fill="{col}" fill-opacity="0.12"/>
<line x1="{L}" x2="{W - R}" y1="{py(0):.1f}" y2="{py(0):.1f}" stroke="#888" stroke-dasharray="4 4"/>
<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>
<text x="{L - 6}" y="{py(hi) + 4:.1f}" font-size="12" text-anchor="end" fill="#444">{money(hi)}</text>
<text x="{L - 6}" y="{py(0) + 4:.1f}" font-size="12" text-anchor="end" fill="#444">$0</text>
<text x="{L - 6}" y="{py(lo) + 4:.1f}" font-size="12" text-anchor="end" fill="#444">{money(lo)}</text>
<text x="{L}" y="{H - 10}" font-size="12" fill="#444">{lab(cv[0][0])}</text>
<text x="{W - R}" y="{H - 10}" font-size="12" text-anchor="end" fill="#444">{lab(cv[-1][0])}</text>
<circle cx="{px(len(ys) - 1):.1f}" cy="{py(ys[-1]):.1f}" r="4" fill="{col}"/>
</svg>
"""
    png = chart_png(b, cv, xs, ys, col)
    path = f"charts/{b['bot']}.png" if png else f"charts/{b['bot']}.svg"
    CHARTS[path] = png or svg
    # Plain relative link, no "?v=" on the end: the GitHub phone app showed a broken picture with it (Jan, 3 Dec).
    return [f"![P&L chart]({path})", ""]


def chart_png(b, cv, xs, ys, col):
    """The same chart as a PNG (Jan, 3 Dec: the SVG showed as a broken picture in the GitHub phone app). Needs
    matplotlib (pages.yml installs it for this step); None without it, then the SVG is used."""
    try:
        import io
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.ticker import FuncFormatter
    except Exception:
        return None
    try:
        when = [dt.datetime.fromtimestamp(x, dt.timezone.utc).astimezone(SE) for x in xs] if xs and \
            not isinstance(xs[0], int) else list(range(len(ys)))
        fig, ax = plt.subplots(figsize=(6.4, 2.8), dpi=150)
        ax.plot(when, ys, color=col, linewidth=2)
        ax.fill_between(when, ys, 0, color=col, alpha=0.12)
        ax.axhline(0, color="#888", linestyle="--", linewidth=1)
        ax.plot([when[-1]], [ys[-1]], "o", color=col)
        ax.set_title(f"{b['label']}: P&L since the start (now {money(ys[-1])})", fontsize=10, loc="left")
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: money(v)))
        if not isinstance(when[0], int):
            import matplotlib.dates as mdates
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b", tz=SE))
            ax.xaxis.set_major_locator(mdates.AutoDateLocator(maxticks=6))
        else:
            ax.set_xticks([])
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.tick_params(labelsize=8)
        fig.tight_layout()
        out = io.BytesIO()
        fig.savefig(out, format="png", facecolor="white")
        plt.close(fig)
        return out.getvalue()
    except Exception as e:                      # a chart problem never stops the page
        print(f"livepage: PNG chart failed ({e}), using the SVG")
        return None


def state(b):
    if b.get("stopped"):
        return f"STOPPED ({b['stopped']['why']})"
    if b.get("paused"):
        return f"PAUSED ({b['paused'].get('why')})"
    return "betting now" if b.get("live") else "practice run (no real orders)"


def whole_account(bots):
    """{UTC day: [time, $]}: the whole Kalshi account at the last reading of each day when NO bot had bids out. Both bots
    share the account and each one logs only its own bids, so a reading counts as clean only when every bot's newest
    reading (within 20 minutes) shows none of its bids out (Jan, 12 Dec: 11 Dec showed $85.56, the crypto bot had $10
    out at that moment; clean it was $95.48). Falls back to each bot's own acct_days when there are no readings."""
    reads = sorted((r[0], b["bot"], r[1], r[2]) for b in bots for r in (b.get("acct_reads") or []))
    if not reads:
        out = {}
        for b in bots:
            for d, a in (b.get("acct_days") or {}).items():
                if a and (d not in out or a[0] > out[d][0]):
                    out[d] = a
        return out
    def mins(t):
        return dt.datetime.fromisoformat(t[:16]).timestamp() / 60
    newest, out, clean = {}, {}, {}
    for t, bot, bal, bids in reads:
        newest[bot] = (t, bids)
        out[t[:10]] = [t, bal]
        if all(not x or mins(t) - mins(tt) > 20 for tt, x in newest.values()):
            clean[t[:10]] = [t, bal]
    return {**out, **clean}


def daily(bots, days=14):
    """Jan, 11 Dec: "a daily one that summarizes them both". One line per day (newest first): each bot's P&L that
    day and both together. A bot still in practice mode is shown but not added into "Both"."""
    if not bots:
        return []
    names = [PAGE_BOTS.get(b["bot"], b["label"]) + ("" if b.get("live") else " (practice)") for b in bots]
    allday = sorted({d for b in bots for d in (b.get("daily") or {})}, reverse=True)
    if not allday:
        return []
    def cell(x):
        return f"{cmoney(x['pnl'])} ({x['n']} bet{'' if x['n'] == 1 else 's'}, {x['lost']} lost)" if x else "-"
    out = ["## Day by day, both bots", "",
           "Finished bets per day (days run on UTC time, 1 am to 1 am in Stockholm). \"Both\" adds only real money. "
           "\"Whole account\" is all of your Kalshi money (every part) at the last reading that day.", "",
           "| Day | " + " | ".join(names) + " | Both | Whole account |", "|---|" + "---|" * (len(bots) + 2)]
    tot = {"pnl": 0.0, "n": 0}
    accts = whole_account(bots)
    for d in allday[:days]:
        xs = [(b.get("daily") or {}).get(d) for b in bots]
        both = sum(x["pnl"] for b, x in zip(bots, xs) if x and b.get("live"))
        n = sum(x["n"] for b, x in zip(bots, xs) if x and b.get("live"))
        tot["pnl"] += both
        tot["n"] += n
        day = dt.date.fromisoformat(d).strftime("%a %-d %b")
        acct = accts.get(d)
        out.append(f"| {day} | " + " | ".join(cell(x) for x in xs) + f" | **{cmoney(both)}** | "
                   + (money(acct[1], False) if acct else "-") + " |")
    shown = min(len(allday), days)
    out += ["", f"Last {shown} day{'s' if shown != 1 else ''} with bets, both real bots together: **{cmoney(tot['pnl'])}** "
            f"on {tot['n']:,} bets, about {cmoney(tot['pnl'] / shown)} a day.", ""]
    return out


def page(bots):
    bots = [b for b in bots if b.get("bot") in PAGE_BOTS]
    bots.sort(key=lambda b: list(PAGE_BOTS).index(b["bot"]))
    # Jan, 11 Dec: "I don't want to see paper there". A bot still in practice mode gets one line, no card, no bets;
    # once it bets real money its card counts only real bets (dashboard.live_rows keeps live and practice apart).
    practice = [b for b in bots if not b.get("live")]
    bots = [b for b in bots if b.get("live")]
    real = [b for b in bots if b.get("live")]
    out = ["# Real money bots (private)", "",
           "Only you can see this page: the Kalshi crypto bot and the Kalshi FX metals bot, from the bots' own "
           "notebooks.", "",
           "```diff", diffline("Both real bots, since the start", sum(b.get("pnl") or 0 for b in real))]
    out += [diffline(f"{PAGE_BOTS.get(b['bot'], b['label'])} bot, since the start", b.get("pnl") or 0) for b in real]
    # Jan, 12 Dec ("Both real bots show 0.21 although it's the profit of crypto only?"): at 01:59 the FX bot had no
    # finished bet yet in the new day, which starts at 1 am Stockholm (midnight UTC). Each bot's today now has its own
    # line with its bet count, and the box says when the day starts.
    out += [diffline("Both real bots, today (since 1 am)", sum(b.get("today") or 0 for b in real))]
    out += [diffline(f"{PAGE_BOTS.get(b['bot'], b['label'])} bot, today", b.get("today") or 0)
            + f" ({b.get('today_n') or 0} bet{'' if (b.get('today_n') or 0) == 1 else 's'})" for b in real]
    out += ["```", "Green lines are money won, red lines money lost (it's GitHub's colour box, nothing was deleted). "
            "\"Today\" starts at 1 am Stockholm time.", ""]
    if practice:
        out += ["Not shown, still in practice mode (no real money): "
                + ", ".join(PAGE_BOTS.get(b["bot"], b["label"]) for b in practice) + ".", ""]
    for b in bots:
        out += [f"## {b['label']}", "", f"*{state(b)}*. {b['say']}", ""]
        rows = [("P&L since the start", f"**{cmoney(b.get('pnl'))}**"),
                ("Today", f"{cmoney(b.get('today'))} ({b.get('today_n') or 0} bets)"),
                ("Avg per day", f"{cmoney(b['per_day']['v'])} (P&L ÷ {'1 day' if b['per_day']['d'] < 1.5 else f"{b['per_day']['d']:.0f} days"} since it started"
                 + (", up to the stop" if b.get("stopped") else "")
                 + (f"; paper twin {cmoney(b['twin_per_day']['v'])}" if b.get("twin_per_day") else "") + ")"
                 if b.get("per_day") else "-"),
                ("Finished bets", f"{b.get('finished', 0):,} ({b.get('won', 0):,} won, {b.get('lost', 0):,} lost)"),
                ("Money put in", money(b.get("put_in"), False)),
                ("Per $100 bet", cmoney(b.get("per1"))),
                ("Money it can bid with", f"{b['bal_parts']} ({se(b.get('bal_at'))})") if b.get("bal_parts") else
                ("Account now", f"{money(b.get('bal_now'), False)} ({se(b.get('bal_at'))})" if b.get("bal_now") is not None else "-"),
                ("Bet size", money(b.get("bet"), False) if isinstance(b.get("bet"), (int, float)) else str(b.get("bet") or "-")),
                ("Open bets", f"{b.get('open_n', 0)} ({money(b.get('open_cost'), False)} out)")]
        if b.get("twin"):
            rows.append((f"Paper twin {b['twin']}, same time",
                         f"{cmoney(b.get('twin_pnl'))} on {b.get('twin_n', 0):,} bets"
                         + (f", {money(b['twin_per1'])} per $100" if b.get("twin_per1") is not None else "")))
        rows.append(("Last heard", se(b.get("last_seen"))))
        out += ["| | |", "|---|---|"] + [f"| {k} | {v} |" for k, v in rows] + [""]
        out += chart(b)
        if b.get("recent"):
            out += ["Last finished bets:", ""]
            for r in b["recent"]:
                how = f" ({r['n']:g} shares at {r['p']:g}c)" if r.get("n") and r.get("p") is not None else ""
                out.append(f"- {se(r['at'])}: {r['t']}, bet {money(r.get('cost'), False)}{how}, {cmoney(r.get('pnl'))}")
            out.append("")
        if b.get("open_list"):
            out += ["Open bets:", ""]
            for o in b["open_list"][:15]:
                when = f"kick-off {se(o['kick'])}{' (about)' if o.get('guess') else ''}" if o.get("kick") else \
                       (f"ends {se(o['close'])}" if o.get("close") else "")
                out.append(f"- {o['t']}, {money(o.get('cost'), False)} {when}".rstrip())
            out.append("")
    # Jan, 11 Dec: "day by day should be in the end ... as days start piling up it will take long to scroll"
    out += daily(bots)
    out += [f"{STAMP} Updated {se(dashboard.bot.iso())} Stockholm time. Losses are real money; "
            "a week of bets is still mostly luck."]
    return "\n".join(out) + "\n"


def put(path, text, message):
    """Write one file of the private repo when it changed (the time line aside). True when written."""
    token = os.environ["LIVE_LOG_TOKEN"]
    api = f"https://api.github.com/repos/{livelogs.PRIVATE}/contents/{path}"
    h = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": livelogs.UA,
         "X-GitHub-Api-Version": "2022-11-28"}
    sha, old = None, b""
    try:
        with urllib.request.urlopen(urllib.request.Request(api, headers=h), timeout=30) as r:
            cur = json.load(r)
        sha, old = cur["sha"], base64.b64decode(cur["content"])
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    data = text if isinstance(text, bytes) else text.encode()           # PNG charts come as bytes
    if old.split(STAMP.encode())[0] == data.split(STAMP.encode())[0]:
        return False
    body = {"message": message, "content": base64.b64encode(data).decode()}
    if sha:
        body["sha"] = sha
    req = urllib.request.Request(api, data=json.dumps(body).encode(), headers={**h, "Content-Type": "application/json"},
                                 method="PUT")
    with urllib.request.urlopen(req, timeout=30):
        pass
    return True


def push(text):
    n = sum(put(p, svg, "real-money chart") for p, svg in CHARTS.items())   # pictures first, so the page finds them
    return f"private page {'updated' if put(PATH, text, 'real-money page') else 'unchanged'}, {n} chart(s) updated"


def main():
    import bot
    tracks = bot.load_tracks()
    text = page(dashboard.live_rows(tracks))
    if os.environ.get("LIVE_LOG_TOKEN") and (sys.argv[1:2] != ["print"]):
        print(push(text))
    else:
        print(text)


if __name__ == "__main__":
    main()
