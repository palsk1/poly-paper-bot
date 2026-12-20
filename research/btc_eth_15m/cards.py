"""Render two separate frozen forward-test accounts, including before day one."""
import datetime as dt
import json
import random
from collections import defaultdict
from html import escape
from pathlib import Path

STATE = Path(__file__).resolve().parents[2] / "state" / "btc_eth_15m.json"
VERSION = "btc-eth-v1"
START = dt.date(2026, 12, 21)


def dates_due(today):
    return [(START + dt.timedelta(days=i)).isoformat() for i in range(min(30, (today-START).days))]


def money(x):
    return f'<span class="{"pos" if x>0 else "neg" if x<0 else ""}">{x:+.2f}</span>'


def uncertainty(values):
    n = len(values)
    if n < 7:
        return "Too early"
    rng = random.Random(20261221)
    samples = []
    for _ in range(2000):
        draw = []
        for _ in range((n+1)//2):
            i = rng.randrange(n)
            draw.extend((values[i], values[(i+1) % n]))
        samples.append(sum(draw[:n]))
    samples.sort()
    return f"{samples[50]:+.2f} to {samples[1949]:+.2f}"


def card(days, model, name, explanation, complete):
    results = {d: row[model] for d, row in days.items()}
    fills = [f for row in results.values() for f in row["fills"]]
    rounds = defaultdict(float)
    for f in fills:
        rounds[f["time"]] += float(f["net"])
    net = peak = drawdown = 0
    for t in sorted(rounds):
        net += rounds[t]
        peak = max(peak, net)
        drawdown = max(drawdown, peak-net)
    fees = sum(float(f["fee"]) for f in fills)
    volume = sum(float(f["price"])*int(f["qty"]) for f in fills)
    def total(k):
        return sum(row["cases"][k] for row in results.values())
    daily = [row["cases"]["2"] for row in results.values()]
    settled = complete and not any(r["pending_any"] for r in results.values())
    interval = uncertainty(daily) if settled and fills else "Insufficient data"
    misses = sum(r["signals"] - r["pending"] - len(r["fills"]) for r in results.values())
    headline = (money(net) + " USD net" if fills else
                "Waiting for first daily score" if not days else "No settled buys yet")
    activity = (f'{sum(r["signals"] for r in results.values())} signals · {len(fills)} settled · {misses} missed · {sum(r["pending"] for r in results.values())} pending'
                if days else 'See the <a href="#intraday-paper">intraday preview</a> above. Updated after each full UTC day.')
    if days:
        activity += f' · {len(fills)/len(days):.1f} buys/day · ${(volume+fees)/len(days):.2f} spent/day · {net/len(days):+.2f} USD net/day'
    without_best = net-max(daily,default=0)
    passed = (len(fills)>=100 and without_best>0 and all(total(k)>0 for k in ("1","2","3","limit")))
    verdict = ("Meets the paper checks" if passed else "Did not meet the paper checks") if len(days)==30 and settled else "Awaiting 30 complete days"
    rows = "".join(f'<tr><td>{escape(d)}</td><td>{days[d]["usable"]}/{days[d].get("expected",190)}</td>'
                   f'<td>{len(r["fills"])}</td><td>{money(r["cases"]["2"])}</td></tr>'
                   for d,r in reversed(list(results.items())))
    table = ('<div class="scroll"><table><thead><tr><th>UTC day</th><th>Books</th><th>Buys</th>'
             '<th>Net $</th></tr></thead><tbody>'+rows+'</tbody></table></div>') if rows else ""
    tests = " · ".join(f'{k}s {money(total(k))}' for k in ("1","2","3","5"))
    return f"""<article class="card" id="btc-eth-{model.lower()}">
      <div class="name">{name}</div><p class="sub">{explanation}</p>
      <div class="pot big">{headline}</div>
      <div class="meta">{activity}</div>
      <div class="kv"><div>Volume before fees</div><div>${volume:.2f}</div>
      <div>Trading fees</div><div>${fees:.2f}</div>
      <div>Biggest fall</div><div>${drawdown:.2f}</div>
      <div>95% range, USD</div><div>{interval}</div></div>
      <details><summary>Daily results and timing</summary>
      <div class="kv"><div>Gross profit</div><div>{money(net+fees)} USD</div>
      <div>Cost with fees</div><div>${volume+fees:.2f}</div>
      <div>Worst day</div><div>{money(min(daily)) if daily else "—"}</div>
      <div>Net without best day</div><div>{money(without_best) if daily else "—"}</div></div>
      <p class="sub">{verdict}. For further paper testing only.</p>
      <p class="sub">Net USD by delay · {tests}<br>Paying the full price limit at 2s · {money(total("limit"))}</p>
      {table}</details></article>"""


def render(today=None, state=STATE):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    due = dates_due(today)
    db = json.loads(state.read_text()) if state.exists() else {"version": VERSION, "days": {}}
    if db["version"] != VERSION:
        raise ValueError("Wrong paper version")
    days = {d: db["days"][d] for d in due if d in db["days"]}
    gaps = len(due)-len(days)
    thin = sum(row["usable"] < .9*row.get("expected",190) for row in days.values())
    msg = f'{len(days)}/30 days scored · 21 Dec 2026 – 19 Jan 2027 UTC'
    if today <= START:
        msg += " · First results due 22 Dec"
    if days:
        msg += f" · Last date {max(days)}"
    if gaps or thin:
        msg += f" · {gaps} missing days · {thin} days below 90% coverage"
    out = '<p class="note">'+msg+'</p>'
    out += card(days,"ML","Logistic model","Adjusts the market odds using price moves, volatility and the size of bids on each side.",not(gaps or thin))
    out += card(days,"gaussian","Normal model","Estimates the chance of finishing above the opening level from distance, recent swings and time left.",not(gaps or thin))
    return out + ('<p class="note">Daily replay. No historical profits included. The two models can buy the same contract. '
                  'The 95% range resamples two-day blocks after seven days and measures uncertainty in the observed total. '
                  'Coverage counts usable observations against listed rounds eligible after the opening reference window. '
                  '<a href="https://github.com/palsk1/poly-paper-bot/tree/main/research/btc_eth_15m">Rules and limits</a></p>')
