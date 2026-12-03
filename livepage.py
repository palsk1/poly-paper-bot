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


def chart(b, points=24):
    """Jan, 3 Dec ("can't add a chart can u?"): P&L since the start as a line chart. GitHub draws ```mermaid blocks
    (web and app), so no picture file is needed. One point per finished-bet step, thinned to ~24 points."""
    cv = [c for c in (b.get("curve") or []) if c and c[1] is not None]
    if len(cv) < 3:
        return []
    if len(cv) > points:
        step = (len(cv) - 1) / (points - 1)
        cv = [cv[round(i * step)] for i in range(points)]
    lab, ys = [], []
    for t, y in cv:
        d = se(t).split(" ")
        lab.append(f'"{d[0]} {d[1]}"' if len(d) > 1 else '" "')
        ys.append(round(float(y), 2))
    lo, hi = min(ys + [0]), max(ys + [0])
    pad = max(1.0, (hi - lo) * 0.1)
    return ["```mermaid", "xychart-beta", f'    title "P&L since the start ($)"',
            f"    x-axis [{', '.join(lab)}]", f"    y-axis \"$\" {round(lo - pad, 2)} --> {round(hi + pad, 2)}",
            f"    line [{', '.join(str(y) for y in ys)}]", "```", ""]


def state(b):
    if b.get("stopped"):
        return f"STOPPED ({b['stopped']['why']})"
    if b.get("paused"):
        return f"PAUSED ({b['paused'].get('why')})"
    return "betting now" if b.get("live") else "practice run (no real orders)"


def page(bots):
    real = [b for b in bots if b.get("live")]
    out = ["# Real money bots (private)", "",
           "Only you can see this page. Same numbers as the old \"Real money\" block on the dashboard, from the bots' "
           "own notebooks.", "",
           "```diff", diffline("All real bots, since the start", sum(b.get("pnl") or 0 for b in real)),
           diffline("All real bots, today", sum(b.get("today") or 0 for b in real))]
    out += [diffline(f"{b['label']}, since the start", b.get("pnl") or 0) for b in real]
    out += ["```", ""]
    for b in bots:
        out += [f"## {b['label']}", "", f"*{state(b)}*. {b['say']}", ""]
        rows = [("P&L since the start", f"**{cmoney(b.get('pnl'))}**"),
                ("Today", f"{cmoney(b.get('today'))} ({b.get('today_n') or 0} bets)"),
                ("Finished bets", f"{b.get('finished', 0):,} ({b.get('won', 0):,} won, {b.get('lost', 0):,} lost)"),
                ("Money put in", money(b.get("put_in"), False)),
                ("Per $100 bet", cmoney(b.get("per1"))),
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
    out += [f"{STAMP} Updated {se(dashboard.bot.iso())} Stockholm time. Losses are real money; "
            "a week of bets is still mostly luck."]
    return "\n".join(out) + "\n"


def push(text):
    token = os.environ["LIVE_LOG_TOKEN"]
    api = f"https://api.github.com/repos/{livelogs.PRIVATE}/contents/{PATH}"
    h = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json", "User-Agent": livelogs.UA,
         "X-GitHub-Api-Version": "2022-11-28"}
    sha, old = None, ""
    try:
        with urllib.request.urlopen(urllib.request.Request(api, headers=h), timeout=30) as r:
            cur = json.load(r)
        sha, old = cur["sha"], base64.b64decode(cur["content"]).decode()
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    if old.split(STAMP)[0] == text.split(STAMP)[0]:
        return "private page unchanged"
    body = {"message": "real-money page", "content": base64.b64encode(text.encode()).decode()}
    if sha:
        body["sha"] = sha
    req = urllib.request.Request(api, data=json.dumps(body).encode(), headers={**h, "Content-Type": "application/json"},
                                 method="PUT")
    with urllib.request.urlopen(req, timeout=30):
        pass
    return "private page updated"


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
