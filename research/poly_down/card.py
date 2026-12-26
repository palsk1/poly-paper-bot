"""BTC/5m paper account, separate from the intraday snapshot."""
import datetime as dt
import json
from .account import PREVIEW, STATE, START, account, read, due, thin


def money(v):
    color="pos" if v>0 else "neg" if v<0 else ""
    return f'<span class="{color}">{v:+.2f}</span>'


def stamp(seconds):
    return dt.datetime.fromtimestamp(seconds,dt.timezone.utc).strftime("%d %b %H.%M UTC")


def deep_quotes(days):
    """Keep the original first attempt. Only depth already seen at decision counts."""
    return {d: dict(row, orders=[o for o in row["orders"] if o.get("depth", 0) >= 100])
            for d, row in days.items()}


def preview(path=PREVIEW):
    if not path.exists():
        return '<p class="note">Intraday update pending. See the completed days below.</p>'
    data=json.loads(path.read_bytes())
    rows=""
    for k,name in [("ML","Logistic"),("gaussian","Normal"),("btc60","Last minute"),("down","Down momentum")]:
        r=data["rows"][k]
        rows+=(f'<tr><td>{name}</td><td>{int(r["signals"])}</td><td>{int(r["buys"])}</td>'
               f'<td>{int(r["pending"])}</td><td>{r["cost"]:.2f}</td>'
               f'<td>{money(r["net"]) if r["buys"] else "—"}</td></tr>')
    tag="Pre-test sample" if dt.date.fromisoformat(data["day"])<START else "Provisional"
    return f"""<article class="card" id="intraday-paper">
    <div class="name">Latest activity <span class="tag">{tag}</span></div>
    <p class="sub">Recording through {stamp(data["latest"]/1000)}. Checked hourly while the trial runs.</p>
    <div class="scroll"><table><thead><tr><th>Paper model</th><th>Signals</th><th>Settled</th>
    <th>Pending</th><th>Spent $</th><th>Net $</th></tr></thead><tbody>{rows}</tbody></table></div>
    <p class="sub">One UTC day so far, ten units per attempt with no cash cap. Spent includes fees on settled buys.
    A signal can miss its price. This snapshot is separate from the scores below. Never add them together.</p></article>"""


def render(today=None, path=STATE):
    today=today or dt.datetime.now(dt.timezone.utc).date()
    dates=due(today)
    db=read(path)["days"]
    days={d:db[d] for d in dates if d in db}
    gaps=len(dates)-len(days)
    bad=sum(thin(r) for r in days.values())
    unlimited=account(days)
    actual=account(days,bank=300)
    volume=account(days,mode="volume")
    line=account(days,mode="limit")
    mirror=account(days,up=True)
    deep=deep_quotes(days)
    trial=account(deep,bank=300)
    status=f"{len(days)}/30 complete UTC dates recorded · 21 Dec 2026 – 19 Jan 2027"
    if gaps or bad:
        status+=f" · Provisional · {gaps} missing days · {bad} need a retry"
    if not dates:
        status+=" · First results due 22 Dec"
    def net(v):
        return f'{money(v["net"])} USD · {v["buys"]} buys' if v["buys"] else "—"
    headline=(net(actual) if actual["buys"] else
              "Waiting for first daily score" if not days else "No settled buys yet")
    report=""
    if days:
        n=len(days)
        report=f"""<div class="kv"><div>Spent incl. fees</div><div>${actual["cost"]:.2f}</div>
        <div>Trading fees</div><div>${actual["fees"]:.2f}</div>
        <div>Spent per recorded day</div><div>${actual["cost"]/n:.2f}</div>
        <div>Net per recorded day</div><div>{money(actual["net"]/n)} USD</div>
        <div>Largest amount reserved</div><div>${actual["peak_lock"]:.2f}</div>
        <div>Biggest fall</div><div>${actual["dd"]:.2f}</div>
        <div>Net without best day</div><div>{money(actual["no_best"])} USD</div>
        <div>Last signal</div><div>{stamp(actual["last"]) if actual["last"] else "—"}</div></div>"""
    attempts=""
    for d,r in reversed(list(days.items())):
        a=account({d:r})
        attempts+=(f'<tr><td>{d}</td><td>{r["coverage"]}/288</td><td>{a["signals"]}</td>'
                   f'<td>{money(actual["daily"][d])}</td><td>{net(a)}</td></tr>')
    return f"""<article class="card" id="poly-down">
    <div class="name">BTC · Down momentum <span class="tag">POLYMARKET · PAPER ONLY</span></div>
    <p class="sub">Five-minute markets. Follow a fall confirmed by both BTC feeds and recent buying of Down.
    Wait 5 seconds and add 1¢ to the offer, up to the original limit. Ten shares per attempt.</p>
    <div class="pot big">{headline}</div>
    <div class="meta">$300 simulated start · {actual["signals"]} signals · Wins {actual["wins"]} · {actual["missed"]} price or depth misses ·
    {actual["blocked"]} cash skips · {actual["pending"]} pending</div>
    <p class="sub">{status}</p>
    {report}
    <details><summary>Would waiting for a deeper offer help?</summary>
    <p class="sub">Separate $300 simulation. Keep the same ten shares and skip a signal if fewer than
    100 shares are visible at the first decision. Arrival still needs 20. No second attempt.
    This test overlaps the main account. Each row starts fresh. Do not add them together.</p>
    <div class="kv"><div>Eligible Down signals</div><div>{trial["signals"]}</div>
    <div>5s · Down</div><div>{net(trial)}</div>
    <div>5s · Up control</div><div>{net(account(deep,up=True,bank=300))}</div>
    <div>5s · Down, full limit</div><div>{net(account(deep,mode="limit",bank=300))}</div>
    <div>5s · Down, trade support ±1s</div><div>{net(account(deep,mode="volume",bank=300))}</div>
    <div>7s / 10s · Down</div><div>{net(account(deep,delay=7,bank=300))} / {net(account(deep,delay=10,bank=300))}</div>
    <div>5s · Down, biggest fall</div><div>${trial["dd"]:.2f}</div></div>
    <p class="sub">Exploratory. The threshold was selected on past data. Trade support is only known afterwards.</p>
    </details>
    <details><summary>Test the price, volume and opposite direction</summary>
    <p class="sub">The small account starts with $30. Other comparisons use all signals with no cash cap. The Up rule is a control.
    A trade that cleared elsewhere does not guarantee a fill for us.</p>
    <div class="kv"><div>Down · $30 start</div><div>{net(account(days,bank=30))}</div>
    <div>Down · 5s, no cash cap</div><div>{net(unlimited)}</div>
    <div>5s at the full limit</div><div>{net(line)}</div>
    <div>5s with trade support ±1s</div><div>{net(volume)}</div>
    <div>7s / 10s</div><div>{net(account(days,delay=7))} / {net(account(days,delay=10))}</div>
    <div>Up · 5s</div><div>{net(mirror)}</div></div>
    <p class="sub">Each order reserves its full cost through five minutes after the market ends, including misses.
    Pending buys stay reserved. Coverage counts rounds with usable inputs. The recording mirrors Up quotes for Down.</p>
    <div class="scroll"><table><thead><tr><th>UTC day</th><th>Coverage</th><th>Signals</th><th>$300 net</th><th>No cap</th></tr></thead>
    <tbody>{attempts}</tbody></table></div>
    <a href="https://github.com/palsk1/poly-paper-bot/tree/main/research/poly_down">Frozen rule and price assumptions</a>
    </details></article>"""
