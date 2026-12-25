# per recorder minute: last kalshi read second, poly rt; plus carry-forward ladder books
import sys,glob,gzip,json,collections,pickle
sys.path.insert(0,'.'); D=sys.argv[1]   # folder with p1b.pkl p2b.pkl sb.pkl (linked_poly build, three date ranges) and raw.pkl (linked_raw.py)
from gaps.linked_poly import pslug
from concurrent.futures import ProcessPoolExecutor
def one(f):
    kr={};pr={};bk=collections.defaultdict(list);T=set()
    for ln in gzip.open(f,'rt'):
        x=json.loads(ln); 
        if 't' in x: T.add(x['t'])
        if x['k']=='kbook' and x.get('rt') is not None: kr[x['t']]=max(kr.get(x['t'],0),x['rt'])
        elif x['k']=='pbook':
            if x.get('rt') is not None: pr.setdefault(x['t'],[]).append(x['rt'])
            p=pslug(x['s'])
            if p and p[3]=='hour' and 0<p[2]-x['t']<=3700: bk[x['s']].append((x['t'],x.get('rt'),x['b'][:3],x['a'][:3]))
    return kr,{t:(min(v),max(v)) for t,v in pr.items()},dict(bk),T
if __name__=='__main__':
    KR={};PR={};BK=collections.defaultdict(list);T=set()
    with ProcessPoolExecutor(4) as ex:
        for a,b,c,d in ex.map(one,sorted(glob.glob('bt_cache/rec_linked/*.gz'))):
            KR.update(a);PR.update(b);T|=d
            for s,v in c.items(): BK[s]+=v
    pickle.dump((KR,PR,dict(BK),T),open(D+'/raw.pkl','wb'))
    d=sorted(PR[t][0]-KR[t] for t in PR if t in KR); print(len(d),[round(d[int(len(d)*q)],1) for q in(0,.05,.25,.5,.75,.9,.99,.999)]); print('spread in rt',sorted(b-a for a,b in PR.values())[-3:])
