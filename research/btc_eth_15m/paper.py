"""Local historical scoring only, Python 3.11+. No network or broker integration."""
from pathlib import Path
import csv,math,json,sys,datetime as dt
from collections import defaultdict
root=Path(__file__).resolve().parent
w=json.loads((root/'weights.json').read_text())
def valid(b,t):
    return bool(b and b[0] and b[1] and b[0]+b[1]<1 and 0<=t-b[4]<=5)
def probs(r):
    t=r['end']-180
    a,b=r.get('-30'),r.get('0')
    if not valid(a,t-30) or not valid(b,t):return
    def clip(x):return min(3,max(-3,x))
    m=(1+b[0]-b[1])/2
    z=clip(r['z']);v=r['v']-1;L=math.log(m/(1-m))
    x=[1,L/2,z,v,math.log(r['sigma']*10000),(b[2]-b[3])/(b[2]+b[3]),10*(m-(1+a[0]-a[1])/2),r['mom'],z*v,int(r['asset']=='ETH')]
    return m,{'ML':1/(1+math.exp(-L-sum(clip(a)*b for a,b in zip(x,w)))),
              'gaussian':.5*(1+math.erf(r['z']/math.sqrt(2)))}
def fee(p,n):
    return math.ceil((n*p+.07*n*p*(1-p))*10000-1e-8)/10000-n*p
def signals(r):
    pm=probs(r)
    if not pm:return
    m,p=pm
    for model,raw in p.items():
        pred=min(.999,max(.001,raw))
        yes=pred>m;j=int(yes);q=1-r['0'][j];prob=pred if yes else 1-pred
        edge=prob-q-fee(q,10)/10
        if .1-1e-9<=q<=.9+1e-9 and r['0'][2+j]>=10 and edge>=.02:
            yield dict(model=model,ticker=r['id'],time=dt.datetime.fromtimestamp(r['end']-180,dt.timezone.utc).isoformat(),
                       side='yes' if yes else 'no',prob=prob,limit=q,edge=edge)
def execute(r,sig,delay,n,at_limit):
    j=int(sig['side']=='yes');t=r['end']-180;b=r.get(str(delay))
    if not valid(b,t+delay) or (delay>0 and b[4]<=t):return
    if min(b[j+2],r['0'][j+2])<n or 1-b[j]>sig['limit']+1e-9:return
    price=sig['limit'] if at_limit else 1-b[j]
    return price,fee(price,n)
def write(path,rows,keys):
    with path.open('w',newline='',encoding='utf-8') as f:
        wr=csv.DictWriter(f,fieldnames=keys);wr.writeheader()
        for a in rows:wr.writerow({k:round(v,8) if isinstance(v,float) else v for k,v in a.items()})
def run(rows,labels,name):
    records=[];seen=set();dates=set()
    for r in sorted(rows,key=lambda a:(a['end'],a['asset'])):
        if r['asset'] not in ('BTC','ETH'):continue
        assert r['id'] not in seen
        seen.add(r['id'])
        dates.add(dt.datetime.fromtimestamp(r['end']-180,dt.timezone.utc).date().isoformat())
        records.extend((s,r) for s in signals(r))
    write(root/(name+'-signals.csv'),[s for s,_ in records],['model','ticker','time','side','prob','limit','edge'])
    summaries=[];ledger=[]
    for model in ('ML','gaussian'):
        selected=[(s,r) for s,r in records if s['model']==model]
        for delay,n,limit in [(2,10,False),(2,10,True),(0,10,False),(1,10,False),(3,10,False),(5,10,False),(2,25,False),(2,50,False),(2,100,False)]:
            series={d:0 for d in sorted(dates)};cost=gross=fees=pending=count=0
            for s,r in selected:
                fill=execute(r,s,delay,n,limit)
                if not fill:continue
                p,f=fill
                y=labels.get(r['id'])
                if y not in ('yes','no'):
                    pending+=1;continue
                g=n*((y==s['side'])-p);gross+=g;fees+=f;cost+=n*p+f;count+=1
                series[s['time'][:10]]+=g-f
                if (delay,n,limit)==(2,10,False):
                    ledger.append(dict(**s,price=p,qty=n,fee=f,result=y,net=g-f))
            summaries.append(dict(model=model,delay=delay,qty=n,at_limit=limit,signals=len(selected),
                  settled=count,pending=pending,cost=cost,gross=gross,fees=fees,net=gross-fees,
                  positive_days=sum(x>0 for x in series.values()),days=len(series),worst_day=min(series.values())))
    write(root/(name+'-ledger.csv'),ledger,['model','ticker','time','side','prob','limit','edge','price','qty','fee','result','net'])
    write(root/(name+'-summary.csv'),summaries,list(summaries[0]))
    print(name,len(seen),'observations')
    for a in (summaries[0],summaries[9]):print(a['model'],a['settled'],'trades',a['pending'],'pending',round(a['net'],4),'USD')
    return summaries
if __name__=='__main__':
    rows=[];labels={};inputs=sys.argv[1:]
    if not inputs:raise SystemExit('Specify UTC dates YYYYMMDD')
    days=sorted(set(dt.datetime.strptime(day,'%Y%m%d').strftime('%Y%m%d') for day in inputs))
    for day in days:
        rows.extend(json.loads((root/'days'/(day+'.json')).read_text())['rows'])
        labels.update(json.loads((root/'days'/(day+'-labels.json')).read_text()))
    run(rows,labels,days[0]+'-'+days[-1])
