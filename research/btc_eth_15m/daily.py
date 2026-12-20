"""Standalone paper report for the previous UTC day. No repo writes or orders."""
from datetime import datetime,timezone,timedelta
import csv,os,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
day=(datetime.now(timezone.utc)-timedelta(days=1)).strftime('%Y%m%d')
if not '20261221'<=day<='20270119':
    print('Outside the frozen paper period.')
    raise SystemExit(0)
for script in ('test_paper.py','getday.py','paper.py'):
    args=[] if script.startswith('test') else [day]
    subprocess.run([sys.executable,str(here/script),*args],check=True,cwd=here)
with (here/f'{day}-{day}-summary.csv').open() as f:
    rows=list(csv.DictReader(f))
report=['## Paper only · '+day+' UTC','',
        '| Model | Delay (s) | Full limit | Size | Signals | Settled | Pending | Gross USD | Fees USD | Net USD |',
        '|---|---:|---|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
    report.append('| '+' | '.join(r[x] for x in ('model','delay','at_limit','qty','signals','settled','pending','gross','fees','net'))+' |')
message='\n'.join(report)+'\n'
print(message)
if os.getenv('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf-8') as f:f.write(message)
