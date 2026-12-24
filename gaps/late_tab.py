import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_look import *
SIG={"nba":2.0,"nhl":0.30,"nfl":1.75,"ncaaf":2.1,"ncaamb":1.75,"wnba":2.0,"ncaawb":1.9}
def rows(gs,sport,delay=60,maxleft=720):
    out=[]
    for g in gs:
        for i,m in enumerate(g["mins"]):
            t,bid,ask=m[0],m[1],m[2]
            if bid is None or ask is None or not(0<bid<ask<=100) or ask-bid>10: continue
            k=bisect.bisect_right(g["w"],t-delay)-1
            if k<0: continue
            w,left,lead,n=g["plays"][k]
            if left<=0 or left>maxleft or t-w>900: continue
            yes=bid+ask>100
            b,a=(bid,ask) if yes else (100-ask,100-bid)
            if b<85 or a>100: continue
            L=lead if yes else -lead
            z=L/(SIG[sport]*math.sqrt(left/60+0.25))
            win=g["res"]==(1 if yes else 0)
            # surely filled: own bid falls below p in the next 1/3/5 minutes
            p=b+1 if a-b>1 else b
            lo=[]
            for q in g["mins"][i+1:i+6]:
                x=q[4] if yes else (None if q[5] is None else 100-q[5])
                lo.append(999 if x is None else x)
            f=next((j+1 for j,x in enumerate(lo) if x<p),0)
            out.append(dict(ev=g["ev"],t=t,left=left,L=L,z=z,b=b,a=a,p=p,win=win,f=f,s=sport,gt=g["t0"]))
    return out
def agg(R,key,px="p",filt=None):
    d=collections.defaultdict(lambda:[0,0.,0.,set(),0])
    for r in R:
        if filt and not filt(r): continue
        k=key(r); x=d[k]; c=r[px]/100; fee=(0.07 if px=="a" else 0.0175)*c*(1-c)
        x[0]+=1; x[1]+=c+fee; x[2]+=r["win"]; x[3].add(r["ev"]); x[4]+=not r["win"]
    for k in sorted(d): x=d[k]; print("   ",k,f"{x[0]} min, {len(x[3])} games, {(x[2]-x[1])/x[1]*100:+.2f} per $100, avg {x[1]/x[0]*100:.1f}c, lost {x[4]}")
zb=lambda z: "z<0.5" if z<.5 else "z0.5-1" if z<1 else "z1-1.5" if z<1.5 else "z1.5-2" if z<2 else "z2-2.5" if z<2.5 else "z2.5-3" if z<3 else "z3+"
pb=lambda b: "85-89" if b<90 else "90-94" if b<95 else "95-97" if b<98 else "98-99"
if __name__=="__main__":
    for s in sys.argv[1:]:
        gs=games(s); c=cut(gs,s); R=rows([g for g in gs if g["t0"]<c],s)
        print("==",s,len(R))
        for nm,px,f in (("always filled at bid+1",'p',None),("surely filled within 5 min (price fell through)",'p',lambda r:r['f']),("buy at ask",'a',lambda r:r['a']<100)):
            print(" ",nm); agg(R,lambda r:pb(r['b']),px,f); agg(R,lambda r:(pb(r['b']),zb(r['z'])),px,f)
