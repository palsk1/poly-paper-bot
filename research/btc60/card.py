"""This account is never part of the three-minute account totals."""
import datetime as dt
from .collect import STATE, due, incomplete, read
from .model import trades


def money(x):
    color = "pos" if x>0 else "neg" if x<0 else ""
    return f'<span class="{color}">{x:+.2f}</span>'


def render(today=None, path=STATE):
    dates = due(today or dt.datetime.now(dt.timezone.utc).date())
    store = read(path)["days"]
    days = {d:store[d] for d in dates if d in store}
    missing = len(dates)-len(days)
    thin = sum(incomplete(r) for r in days.values())
    orders = [o for row in days.values() for o in row["orders"]]
    pending = sum(not o["result"] and "2" in o["prices"] for o in orders)
    absent = sum("5" in o["prices"] and "volume" not in o for o in orders)
    def buys(lag=2,limit=False,w=None):
        return [v for r in days.values() for v in trades(r,lag,limit,w)]
    primary = buys()
    five = buys(5)
    def net(fills):
        return sum(t["net"] for t in fills)
    def stat(fills):
        return f'{money(net(fills))} USD · {len(fills)} buys' if fills else 'No settled buys'
    def flow(w, cap=True):
        if absent:
            return f'{absent} missing trade windows'
        return stat(buys(5,cap,w))
    peak = total = dd = 0
    for t in primary:
        total += t["net"]
        peak = max(peak,total)
        dd = max(dd,peak-total)
    tag = f'{len(days)}/30 days · 21 Dec 2026 – 19 Jan 2027 UTC'
    if not dates:
        tag += ' · First results due 22 Dec'
    if missing or thin:
        tag += f' · Provisional · {missing} missing days · {thin} days need a retry'
    details = []
    for d,r in reversed(days.items()):
        normal = list(trades(r))
        delayed = list(trades(r,5))
        details.append(f'<tr><td>{d}</td><td>{r["covered"]}/{r["expected"]}</td>'
                       f'<td>{r["usable"]}</td><td>{len(normal)}</td><td>{money(net(normal)) if normal else "—"}</td>'
                       f'<td>{money(net(delayed)) if delayed else "—"}</td></tr>')
    def less_best(lag,cap=False):
        values = [net(trades(r,lag,cap)) for r in days.values()]
        return money(sum(values)-max(values)) if values and buys(lag,cap) else "—"
    def sides(fills):
        return " · ".join(side.upper()+" "+stat([t for t in fills if t["side"]==side])
                         for side in ("yes","no"))
    verdict = "Awaiting 30 complete days"
    if len(days)==30 and not thin:
        check = (len(primary)>=100 and len(five)>=100 and net(buys(5,True,1000))>0 and
                 all(net(buys(l,c))>max(0,max(net(trades(r,l,c)) for r in days.values()))
                     for l,c in ((2,False),(5,False),(5,True))))
        verdict = "Meets the paper checks" if check else "Did not meet the paper checks"
    headline = (money(total)+' USD net' if primary else
                "Waiting for first daily score" if not days else "No settled buys yet")
    activity = (f'2s · {len(orders)} signals · {len(primary)} settled · {len(orders)-pending-len(primary)} missed · {pending} pending'
                if days else 'See the <a href="#intraday-paper">intraday preview</a> above.')
    if days:
        cost = sum(10*t["price"]+t["fee"] for t in primary)
        activity += f' · {len(primary)/len(days):.1f} buys/day · ${cost/len(days):.2f} spent/day · {total/len(days):+.2f} USD net/day'
    return f"""<article class="card" id="btc60">
    <div class="name">BTC · Last minute <span class="tag">PAPER ONLY</span></div>
    <p class="sub">Kalshi · 15 minutes · With one minute left, compare a median BTC dollar price with the market target.
    Ten contracts per attempt. Separate account.</p>
    <div class="pot big">{headline}</div>
    <div class="meta">{activity}</div>
    <p class="sub">{tag}</p>
    <div class="kv"><div>5s at displayed price</div><div>{stat(five)}</div>
    <div>5s displayed price + trades ±250ms</div><div>{flow(250,False)}</div>
    <div>5s at full price limit</div><div>{stat(buys(5,True))}</div>
    <div>5s full limit + trades ±1s</div><div>{flow(1000)}</div>
    <div>5s full limit + trades ±250ms</div><div>{flow(250)}</div></div>
    <p class="sub">Trade support is a check after the fact. Other buyers traded at least ten contracts on the same side
    at or below the indicated price, both before and after the simulated arrival. This cannot confirm a fill.</p>
    <details><summary>Both sides, costs and daily results</summary>
    <p class="sub">2s · {sides(primary)}<br>5s · {sides(five)}</p>
    <div class="kv"><div>2s gross profit</div><div>{money(sum(t["gross"] for t in primary))}</div>
    <div>2s trading fees</div><div>${sum(t["fee"] for t in primary):.2f}</div>
    <div>2s biggest fall</div><div>${dd:.2f}</div>
    <div>2s without best day</div><div>{less_best(2)}</div>
    <div>5s without best day</div><div>{less_best(5)}</div>
    <div>5s full limit without best day</div><div>{less_best(5,True)}</div></div>
    <p class="sub">{verdict}. For further paper testing only.</p>
    <div class="scroll"><table><thead><tr><th>UTC</th><th>Covered</th><th>Two sides</th><th>2s buys</th><th>2s $</th><th>5s $</th></tr></thead>
    <tbody>{''.join(details)}</tbody></table></div>
    <a href="https://github.com/palsk1/poly-paper-bot/tree/main/research/btc60">Frozen rule and checks</a></details></article>"""
