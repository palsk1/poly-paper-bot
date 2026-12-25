"""When do real trades move, against the play's wall time (ESPN)? Picking dates only."""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from late_tape import *
for s in sys.argv[1:]:
    gs=games(s); c=cut(gs,s); T=tapes(s); prof=collections.defaultdict(list); n=0
    for g in gs:
        if g["t0"]>=c or g["ev"] not in T: continue
        d=T[g["ev"]]; ts=d["ts"]; tr=d["tr"]
        if len(ts)<200: continue
        P=g["plays"]
        ch=[(b[0],b[2]-a[2]) for a,b in zip(P,P[1:]) if b[2]!=a[2]]
        for k,(w,dl) in enumerate(ch):
            if not(ts[0]+90<w<ts[-1]-90): continue
            if (k and w-ch[k-1][0]<25) or (k+1<len(ch) and ch[k+1][0]-w<25): continue
            sg=1 if dl>0 else -1
            def pr(t):
                i=bisect.bisect_right(ts,t)-1
                return tr[i][1]/10 if i>=0 and t-ts[i]<20 else None
            m=pr(w-20)
            if m is None or not 8<m<92: continue
            n+=1
            for o in range(-20,61,2):
                x=pr(w+o)
                if x is not None: prof[o].append(sg*(x-m))
    print(s,"score changes",n); print("  "+"  ".join(f"{o:+d}s {S.mean(v):+.2f}" for o,v in sorted(prof.items())))
