#!/usr/bin/env python3
"""Is a Bitcoin 5-minute wallet lucky, or does it really pick better trades? (24 Dec 2026, the Reddit "$23 an hour" wallet)
Read-only research on public data. Report: backtest/wallet5m_23hour.md.

    python3 wallet5m_line.py days <file>   # day by day: windows, dollars traded, profit, fees, rebates, splits
                                           # <file> = bt_cache/w5w/<first 10 of address>.json.gz from `wallet5m.py whole` (probe w5w_<address>_<days>)
    python3 wallet5m_line.py line          # after `days` and `maker5m.py prep` on speed-data files: every waiting-order fill of the
                                           # wallet next to ALL waiting orders in the same windows; where the price was 1 / 5 / 30 s later

A split of $400 gives 400 Up + 400 Down; every fill is scored at the window's result. In `line`, "c/share later" above 0
means the price moved the wallet's way after the trade, which says skill or luck far sooner than the results do.
"""
import bisect
import collections as C
import datetime as D
import glob
import gzip
import json
import os
import pickle
import statistics as S
import sys
import tempfile
from multiprocessing import Pool

import maker5m as M

PKL = os.path.join(tempfile.gettempdir(), "wallet5m_line.pkl")


def days(src):
    d=json.load(gzip.open(src));A=d['acts'];R=d['res']
    W={}
    reb=C.defaultdict(float);treb=C.defaultdict(float)
    day=lambda t:D.datetime.fromtimestamp(t,D.timezone.utc).strftime('%Y-%m-%d')
    for t,ty,sl,o,sd,p,sz,u,tx in A:
        if ty=='MAKER_REBATE': reb[day(t)]+=u;continue
        if ty=='TAKER_REBATE': treb[day(t)]+=u;continue
        w=W.setdefault(sl,dict(st=int(sl.rsplit('-',1)[1]),split=0,f=[],red=0,ts=None))
        if ty=='SPLIT': w['split']+=u;w['ts']=t
        elif ty=='REDEEM': w['red']+=u
        else: w['f'].append((t-w['st'],o=='Up',sd=='BUY',p,sz,u))
    rows=[]
    for sl,w in W.items():
        up=R[sl]; w['up']=up; cash=-w['split'];sh=[w['split'],w['split']];fee=0;vol=0
        for t,u,b,p,sz,us in w['f']:
            g=sz*p; fee+=(us-g) if b else (g-us); vol+=g
            cash+=-us if b else us
            sh[0 if u else 1]+=sz if b else -sz
        w['sh']=sh;w['fee']=fee;w['vol']=vol
        w['pnl']=cash+(sh[0] if up else sh[1]); w['resid']=w['pnl']-(cash+w['red'])
    pickle.dump((W,dict(reb),dict(treb)),open(PKL,'wb'))
    B=C.defaultdict(list)
    for w in W.values(): B[day(w['st'])].append(w)
    print('day win  vol pnl fee rebate split? buys sells sellshare redeemdiff')
    for k in sorted(B):
        v=B[k];nb=sum(x[2] for w in v for x in w['f']);n=sum(len(w['f']) for w in v)
        print(k,len(v),round(sum(w['vol'] for w in v)),round(sum(w['pnl'] for w in v)),round(sum(w['fee'] for w in v)),round(reb.get(k,0)),round(treb.get(k,0)),sum(w['split']>0 for w in v),nb,n-nb,round(sum(w['resid'] for w in v)))
    print('tot',sum(w['pnl'] for w in W.values()),sum(w['fee'] for w in W.values()),sum(reb.values()),sum(treb.values()))


def one(f):
    W=pickle.load(open(PKL,'rb'))[0]
    d=pickle.load(gzip.open(f,'rb')); day=f.split('/')[-1][:8]
    bt=[x[0] for x in d['bn']];bp=[x[1] for x in d['bn']]
    out=[];un=0;base=[]
    for w,win in d['wins'].items():
        me=W.get(f'btc-updown-5m-{w}')
        if w not in d['res'] or not win['bk'] or not win['tr'] or me is None: continue
        fu=M.window_fair(bt,bp,w)
        if not fu: continue
        up=int(d['res'][w]); bk=win['bk'];bk_t=[b[0] for b in bk]
        def book(r):
            i=bisect.bisect_right(bk_t,r)-1
            return bk[i] if i>=0 else None
        def feat(r,sd,px,sz):
            m=r-22; b=book(m-30); fa=fu(m-5); f2=fu(m-1000)
            if not b or b[1] is None or b[3] is None or fa is None: return None
            s=1 if sd=='b' else -1     # maker long up if b
            res=s*(up-px)
            cost=sz*(px if sd=='b' else 1-px)
            mid=(b[1]+b[3])/2
            mk={}
            for h in (1,5,30):
                bb=book(m+h*1000); mk[h]=s*((bb[1]+bb[3])/2-px) if bb and bb[1] is not None and bb[3] is not None else None
            depth=(px-b[1] if sd=='b' else b[3]-px)  # >0 better than top; <0 behind top
            return dict(day=day,w=w,sz=sz,cost=cost,pnl=res*sz,gap=s*(fa-px),mid=s*(mid-px),mk=mk,dep=depth,mv=s*(fa-f2) if f2 is not None else 0,t=m/1000-w,px=px,sd=sd)
        tr=win['tr'];idx=C.defaultdict(list)
        for j,(r,sd,px,z) in enumerate(tr):
            idx[(sd,round(px,3))].append([r/1000-w,z,j])
            x=feat(r,sd,px,z)
            if x: base.append(x)
        for t,u,b,p,sz,us in me['f']:
            sd='b' if u==b else 'a'; px=round(p if u else 1-p,3)
            c=[x for x in idx.get((sd,px),()) if -7<=x[0]-t<=1 and x[1]>=sz-0.02]
            if not c: un+=1;continue
            x=min(c,key=lambda x:abs(x[0]-(t-2.5))); x[1]-=sz
            y=feat(tr[x[2]][0],sd,px,sz)
            if y: y['lag']=t-x[0]; out.append(y)
    return day,out,un,base
def tab(name,v):
    c=sum(x['cost'] for x in v); q=sum(x['sz'] for x in v)
    if not c: return
    a=lambda k:100*sum(x[k]*x['sz'] for x in v)/q
    m=[]
    for h in (1,5,30):
        y=[x for x in v if x['mk'][h] is not None]; m.append(100*sum(x['mk'][h]*x['sz'] for x in y)/max(1,sum(x['sz'] for x in y)))
    print(f"{name:28s} n{len(v):7d} ${c:10,.0f} pnl/100 {100*sum(x['pnl'] for x in v)/c:+6.2f}  c/share: result {a('pnl') if 0 else 100*sum(x['pnl'] for x in v)/q:+.2f} fairgap {a('gap'):+.2f} mid {a('mid'):+.2f} later1s {m[0]:+.2f} 5s {m[1]:+.2f} 30s {m[2]:+.2f}")


def line():
    fs=sorted(glob.glob(os.path.join(M.CACHE,'*.pkl.gz')))
    with Pool(4) as p: R=p.map(one,fs,chunksize=1)
    O=[x for r in R for x in r[1]];B=[x for r in R for x in r[3]]
    print('days',len(R),'matched',len(O),'unmatched',sum(r[2] for r in R),'lag med',S.median(x['lag'] for x in O),'share of all maker $ %.3f'%(sum(x['cost'] for x in O)/sum(x['cost'] for x in B)))
    tab('WALLET',O);tab('ALL WAITING ORDERS',B)
    tab('wallet, early days',[x for x in O if x['day']<'20261205']);tab('all, early',[x for x in B if x['day']<'20261205'])
    tab('wallet, late days',[x for x in O if x['day']>='20261205']);tab('all, late',[x for x in B if x['day']>='20261205'])
    for nm,e in (('at top',lambda x:abs(x['dep'])<.004),('behind top',lambda x:x['dep']<=-.004),('inside',lambda x:x['dep']>=.004)):
        tab('wallet '+nm,[x for x in O if e(x)]);tab('all '+nm,[x for x in B if e(x)])
    for lo,hi in ((-9,-.04),(-.04,-.02),(-.02,0),(0,.02),(.02,.04),(.04,9)):
        tab(f'wallet gap {lo}..{hi}',[x for x in O if lo<=x['gap']<hi]);tab(f'all gap {lo}..{hi}',[x for x in B if lo<=x['gap']<hi])
    for lo,hi in ((-9,-.02),(-.02,-.005),(-.005,.005),(.005,.02),(.02,9)):
        tab(f'wallet move1s {lo}..{hi}',[x for x in O if lo<=x['mv']<hi]);tab(f'all move1s {lo}..{hi}',[x for x in B if lo<=x['mv']<hi])


if __name__ == "__main__":
    if sys.argv[1:2] == ["days"]:
        days(sys.argv[2])
    elif sys.argv[1:2] == ["line"]:
        line()
    else:
        print(__doc__)
