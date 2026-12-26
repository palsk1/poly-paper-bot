"""Static dashboard components. No live-log access and no state writes."""
import datetime as dt
from html import escape
from .ledger import CASH, UTC, journal, orders, score, stamp


def money(x):
    if abs(x) < .0000001:
        return "$0.00"
    sign, css = ("+", "pos") if x>0 else ("−", "neg")
    places = 3 if abs(x)<.01 else 2
    return f'<span class="{css}">{sign}${abs(x):.{places}f}</span>'


def moment(ts):
    return dt.datetime.fromtimestamp(ts, UTC).strftime("%d %b %H.%M")


def kv(rows):
    return '<div class="kv">'+''.join(f'<div>{k}</div><div>{v}</div>' for k,v in rows)+'</div>'


def chart(a, base):
    if len(a) < 2:
        return ""
    low = min(*a, *base, -.005)
    high = max(*a, *base, .005)
    def y(v):
        return 7+65*(high-v)/(high-low)
    def line(values, style):
        pts = " ".join(f"{4+312*i/(len(values)-1):.2f},{y(v):.2f}" for i,v in enumerate(values))
        return f'<polyline points="{pts}" fill="none" stroke-width="2" {style}/>'
    return ('<svg role="img" aria-label="Cumulative paper profit compared with the same bids before filtering" '
            'viewBox="0 0 320 80" style="width:100%;max-height:120px;display:block">'
            f'<path d="M4 {y(0):.2f}H316" stroke="var(--axis)"/>'
            + line(base,'stroke="var(--s2)" stroke-dasharray="4 3"')
            + line(a,'stroke="var(--s1)"')+'</svg>'
            '<div class="sub"><span style="color:var(--s1)">━</span> This rule &nbsp; '
            '<span style="color:var(--s2)">┄</span> Unfiltered paper · net USD by round</div>')


def card(key, name, desc, s, base, days):
    fills = s["buys"]
    n, w, p = len(fills), s["wins"], len(s["pending"])
    delta = s["net"]-base["net"]
    rate = money(s["net"]*100/s["cost"]) if s["cost"] else "—"
    headline = money(s["net"])+" net" if n else ("Awaiting settlement" if p else "Waiting for a first buy")
    headline += f' · ${CASH+s["net"]:.2f} paper balance'
    status = (f'{s["placed"]} bids · {n} buys · {p} pending · {s["placed"]-n-p} unfilled'
              f' · {s["blocked"]} filtered out')
    if s["incomplete"]:
        status += f' · Provisional, {s["incomplete"]} buys with incomplete trade data'
    metrics = kv([("Vs unfiltered paper", money(delta) if n or base["buys"] else "—"),
                  ("Wins / losses", f'{w} / {n-w} · {w/n:.1%}' if n else "—"),
                  ("Average per UTC day", money(s["net"]/days) if n else "—"),
                  ("Net per $100 spent", rate),
                  ("Spent incl. fees", f'${s["cost"]:.2f}'),
                  ("Biggest fall", f'${s["dd"]:.2f}'),
                  ("Worst 15 minutes", money(s["worst"]) if n else "—")])
    more = kv([("Trading fees", f'${s["fees"]:.4f}'), ("Partial buys", s["partial"]),
               ("Still reserved", f'${s["locked"]:.2f}'), ("Peak reserved", f'${s["peak"]:.2f}'),
               ("Skipped for cash", s["no_cash"])])
    recent = ""
    for b in sorted(fills+s["pending"],key=lambda r:r["when"],reverse=True)[:10]:
        f = b["fill"]
        qty = f["shares"] if f else b["size"]
        label = "Pending" if not f else money(f["pnl"])
        cost = f["cost"] if f else b["size"]*b["price"]
        coin = escape(b["key"].split("-")[0][2:-3])
        recent += (f'<div class="bet"><b>{coin} {b["side"].upper()}</b> · {label}'
                   f'<div class="m">{moment(b["when"])} UTC · {qty:g} × {100*b["price"]:.1f}¢ · ${cost:.2f}</div></div>')
    return f"""<article class="card" id="kalshi-{key}">
      <div class="name">{name} <span class="tag">PAPER ONLY</span></div>
      <p class="sub">{desc}</p>
      <div class="pot big">{headline}</div>
      <div class="sub">{status}</div>
      {chart(s['curve'],base['curve']) if n or base['buys'] else ''}
      {metrics}
      <details><summary>Latest buys, open bids and fees</summary>{more}{recent or '<p class="sub">No buys or open bids yet.</p>'}</details>
    </article>"""


def checks(track):
    """One public snapshot per coin. Some symbols can have older timestamps."""
    data = track.get("last_check", {})
    if not data:
        return ""
    rows = ""
    for symbol, row in sorted(data.items(), key=lambda p:p[1]["ts"], reverse=True):
        bid = float(row["bid"])
        if row.get("placed"):
            reason = "Paper bid placed"
        elif bid < .95:
            reason = "Below the 95¢ starting price"
        elif "z_usd" in row:
            reason = ("Dollar price unavailable" if row["z_usd"] is None
                      else "Move too small after dollar adjustment")
        elif "z" in row:
            reason = "Spot price unavailable" if row["z"] is None else "Spot move too small"
        else:
            reason = "No bid"
        rows += (f'<tr><td>{escape(symbol[2:-3])} · {escape(row["side"].upper())}<br>'
                 f'<span class="sub">{moment(stamp(row["ts"]))}</span></td>'
                 f'<td class="r">{100*bid:.1f}¢</td><td>{reason}</td></tr>')
    return ('<details><summary>Why a bid was placed or skipped · latest checks</summary>'
            '<div class="scroll"><table><thead><tr><th>Market · UTC</th><th class="r">Bid</th><th>Base decision</th>'
            '</tr></thead><tbody>'+rows+'</tbody></table></div>'
            '<p class="sub">Last saved check per coin. Times may differ. The price is the best bid on the book. '
            'Both tests apply their own rule only after the base places a paper bid.</p></details>')


def render(track, path, now=None):
    now = now or dt.datetime.now(UTC)
    track = track or dict(closed=[],orders={},unfilled=0)
    raw = orders(journal(path), track) if track["closed"] or track["orders"] or track["unfilled"] else []
    start = stamp(track["created"]) if track.get("created") else int(now.timestamp())
    days = max(1, (now.date()-dt.datetime.fromtimestamp(start, UTC).date()).days+1)
    base, a, b = [score(raw, k) for k in ("all","98","two")]
    last = max([stamp(i["ts"]) for i in track.get("last_check",{}).values() if i.get("ts")]
               + [r["when"] for r in raw]+[0])
    seen = "Last market check "+moment(last)+" UTC" if last else "Waiting for the first eligible market check"
    if last and now.timestamp()-last > 3600:
        seen += " · No recent check in the saved data"
    if track.get("skipped_no_cash"):
        seen += f' · {track["skipped_no_cash"]} reference cash skips'
    if base["incomplete"]:
        seen += f' · Provisional, incomplete trade data on {base["incomplete"]} reference buys'
    intro = (f'<p class="note">Since {moment(start)} UTC · {seen}. Each pot starts at $300 with up to $6 per bid. '
             'Results include the partial first day. Pending bids count only after settlement.</p>'
             f'<div class="card"><div class="name">Unfiltered paper · {money(base["net"]) if base["buys"] else "No settled buys"}'
             f'</div><div class="sub">{len(raw)} bids · {len(base["buys"])} buys · {len(base["pending"])} pending'
             f' · ${base["cost"]:.2f} spent</div>'+checks(track)+'</div>')
    ca = card("98","A · 98¢ or higher","Skip any bid below 98¢. All coins and both sides qualify.",a,base,days)
    cb = card("two","B · Two bids per direction","Keep the first two YES bids and the first two NO bids across all coins per 15-minute round. An unfilled bid still uses a slot. No 98¢ filter.",b,base,days)
    table = ""
    for d in sorted(base["days"], reverse=True)[:45]:
        cells = ""
        for s in (base,a,b):
            _, n, net, _ = s["days"][d]
            cells += f'<td class="r">{money(net) if n else "—"}<br><span class="sub">{n} buys</span></td>'
        table += f'<tr><td>{d}</td>{cells}</tr>'
    detail = ('<details class="card"><summary>Daily comparison · net USD and buys</summary>'
              '<div class="scroll"><table><thead><tr><th>UTC day</th><th class="r">Base</th>'
              '<th class="r">98¢</th><th class="r">Two</th></tr></thead><tbody>'+table+'</tbody></table></div>'
              '<p class="sub">Last 45 days with bids, by order date. A dash means no settled buys.</p></details>') if table else ""
    return (intro+ca+cb+detail+'<p class="note">Same paper signals and queue model. Compare daily crypto results with '
            '<a href="#real">your private real-money page</a>. '
            'The paper watcher checks less often. Actual sizes and fills can differ. The cards overlap, so do not add them. '
            '<a href="https://github.com/palsk1/poly-paper-bot/tree/main/research/kalshi_filters">Rules and limits</a></p>')
