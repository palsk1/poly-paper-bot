"""Second helper: win-chance cushion that also knows the pre-game favourite.
z2 = (lead now + the favourite's usual gain in the time left) / usual swing in the time left.
Picking dates only unless sealed=True is passed by late_final.py."""
import sys,os,statistics as S
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_tape import *
T_={"nba":48,"ncaamb":40,"ncaawb":40,"wnba":40}
ND=S.NormalDist()
def prep(s,sealed=False,delay=60,maxleft=1200):
    gs=games(s); by=allrows(s,sealed,delay,maxleft); n=0
    for g in gs:
        R=by.get(g["ev"])
        if not R: continue
        pre=None
        for m in g["mins"]:
            if m[0]>g["t0"]: break
            if m[1] is not None and m[2] is not None and m[2]-m[1]<=15: pre=(m[1]+m[2])/200
        if pre is None: # first quote in the first 3 minutes of play
            for m in g["mins"]:
                if m[0]>g["t0"]+240: break
                if m[1] is not None and m[2] is not None and m[2]-m[1]<=15: pre=(m[1]+m[2])/200; break
        cv={};cum=0
        nx={m[0]:m for m in g["mins"]}
        for m in g["mins"]: cum+=m[3] or 0; cv[m[0]]=cum
        sig=SIG[s]
        for r in R:
            r["pre"]=pre; r["cum"]=cv[r["t"]]; n+=pre is not None
            q=0 if pre is None else ND.inv_cdf(min(.99,max(.01,pre)))*(1 if r["yes"] else -1)
            lm=r["left"]/60; T=T_[s]
            r["z2"]=(r["L"]+sig*math.sqrt(T)*q*lm/T)/(sig*math.sqrt(lm+.25)) if pre is not None else -9
            m=nx.get(r["t"]+60); r["a1"]=None
            if m and m[1] is not None and m[2] is not None: r["a1"]=m[2] if r["yes"] else 100-m[1]
    return by
def tl(B,days):
    return f"${sum(b['pay']-b['cost'] for b in B)/days:+.2f}/day "+line(B)
if __name__=="__main__":
    for s in sys.argv[1:]:
        by=prep(s); T=tapes(s); X=[r for R in by.values() for r in R]
        days=(max(r["t"] for r in X)-min(r["t"] for r in X))/86400
        print("==",s,len(by),"no pre-game price",sum(1 for R in by.values() if R[0]["pre"] is None),"days",round(days))
        # calibration
        for k in("z","z2"):
            for a,b in((1.5,2),(2,2.5),(2.5,3),(3,3.5),(3.5,9)):
                Y=[r for r in X if 88<=r["b"]<98 and a<=r[k]<b and r["left"]<=720]
                if not Y: continue
                ok=lambda r:88<=r["b"]<98 and a<=r[k]<b and r["left"]<=720
                print(f"  {k} {a}-{b} won {S.mean(r['win'] for r in Y)*100:.1f} mid {S.mean((r['a']+r['b'])/2 for r in Y):.1f} | wait {tl(bids(by,T,ok,s=s),days)} | buy {tl(takes(by,ok,s=s,mx=98),days)}")
