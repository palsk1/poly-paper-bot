"""Opt-in download, public GitHub and Kalshi market history only. No account access."""
import datetime as dt, json, hashlib, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parent
folder=root/'days';folder.mkdir(exist_ok=True)
def fetch(url):
    return json.loads(subprocess.check_output(['curl','--retry','2','-fsSL','--max-time','90',url]))
day=dt.datetime.strptime(sys.argv[1],'%Y%m%d').replace(tzinfo=dt.timezone.utc)
date=day.strftime('%Y%m%d')
if day.date()>=dt.datetime.now(dt.timezone.utc).date():
    raise SystemExit('Use a completed UTC day')
release=fetch('https://api.github.com/repos/palsk1/poly-paper-bot/releases/tags/speed-data')
asset=next(a for a in release['assets'] if a['name']=='speed-'+date+'.jsonl.gz')
url='https://github.com/palsk1/poly-paper-bot/releases/download/speed-data/'+asset['name']
raw=folder/(date+'.json.gz')
if not raw.is_file() or 'sha256:'+hashlib.sha256(raw.read_bytes()).hexdigest()!=asset['digest']:
    tmp=raw.with_suffix('.part')
    subprocess.run(['curl','--retry','2','-fsSL','--max-time','180',url,'-o',str(tmp)],check=True)
    if 'sha256:'+hashlib.sha256(tmp.read_bytes()).hexdigest()!=asset['digest']:raise ValueError('checksum')
    tmp.replace(raw)
subprocess.run(['node',str(root/'extract.js'),str(raw)],check=True)
out={}; eligible=set()
for coin in ('BTC','ETH'):
    end=int(day.timestamp())+86400
    data=fetch(f'https://api.elections.kalshi.com/trade-api/v2/markets?series_ticker=KX{coin}15M&status=settled&limit=200&max_close_ts={end}')
    for m in data['markets']:
        if m['result'] in ('yes','no'):
            out[m['ticker']]=m['result']
            close=dt.datetime.fromisoformat(m['close_time']).timestamp()
            if day.timestamp()+900<close<=end:eligible.add(m['ticker'])
(folder/(date+'-labels.json')).write_text(json.dumps(out))
(folder/(date+'-eligible.json')).write_text(json.dumps(sorted(eligible)))

