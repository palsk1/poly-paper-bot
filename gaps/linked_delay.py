import sys,bisect; sys.path.insert(0,'.'); D=sys.argv[1]   # folder with p1b.pkl p2b.pkl sb.pkl (linked_poly build, three date ranges) and raw.pkl (linked_raw.py)
from gaps.linked_r1 import *
a=[]
for f in('p1','p2','s'): a+=[r for r in pickle.load(open(f'{D}/{f}b.pkl','rb')) if len(r[12])==4 and r[3]=='hour']
rs=results(); KR,PR,BK,T=pickle.load(open(D+'/raw.pkl','rb')); TS=sorted(T)
fe=lambda e:.07 if e<FEE_CUT else .01
def later(b,k):
    out=[];gone=0;same=0;lim=[]
    for o in b:
        i=bisect.bisect_right(TS,o['t'])-1+k
        if i>=len(TS) or TS[i]-o['t']>70*k or TS[i]>=o['ev']-20: gone+=1; continue
        v=[x for x in BK[o['slug']] if x[0]<=TS[i]]
        if not v: gone+=1; continue
        z=max(v,key=lambda x:x[0]); q=z[3] if o['side']=='yes' else [[1-x[0],x[1]] for x in z[2]]
        if not q: gone+=1; continue
        p=q[0][0]; n=min(q[0][1],20/p); f=fe(o['ev']); cost=n*(p+f*p*(1-p)); r=dict(o,p=p,n=n,cost=cost,pnl=n*o['won']-cost,p0=o['p'])
        out.append(r)
        if p<=o['p']+1e-9: lim.append(r)
    return out,lim,gone
for lk in(2,1):
    b,_=bets(a,res=rs,given=None,lag=3,looks=lk); line(b,f'looks {lk}')
    for k in(1,2):
        o,l,g=later(b,k); line(o,f' {k} min later any price ({g} none)'); line(l,f' {k} min later, offer still there')
        d=sorted(x['p']-x['p0'] for x in o); print('    price move c: quart',[round(100*d[int(len(d)*q)],1) for q in(.1,.25,.5,.75,.9)], 'mean',round(100*sum(d)/len(d),2))
    gone=[x for x in b]; 
