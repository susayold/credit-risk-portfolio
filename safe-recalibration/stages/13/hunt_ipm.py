"""Search on ten rounds, building on the previous eight-round witness."""
import sys, gzip, json
from pathlib import Path
sys.path[:0]=['../12','../11']
from price_search import discovery,check,F,solve
import scipy.optimize as so
original=so.linprog
def ipm(*a,**kw):
    if len(kw['b_ub'])>512:kw['method']='highs-ipm'
    return original(*a,**kw)
so.linprog=ipm
from prices import verify,rows
import random
def seed():
    old=json.loads(gzip.open('../12/results/subset8.json.gz').read())
    base=set()
    for d in old['schedules']:
        for u,v in [(1,1),(1,2),(2,1),(3,1)]:
            base.add(tuple(d[:-1]+[u,v,1]))
        for i in range(1,8):
            a=[v+2 if j<i and j+v>i else v for j,v in enumerate(d)]
            base.add(tuple(a[:i]+[1,1]+a[i:]))
        base.add(tuple([1,1]+d))
    return sorted(base)
def lower(doc):
    n=doc['n'];ds=[tuple(d) for d in doc['schedules']]
    assert len(ds)==len(set(ds))==len(doc['known'])
    for d in ds:assert len(d)==n and all(1<=v<=n-i for i,v in enumerate(d))
    p={d:verify(n,{d:F(1)},sol) for d,sol in zip(ds,doc['known'])}
    u={int(i):F(v) for i,v in doc['common']['dual'].items()}
    total=F(0);cost=F(0);s={}
    for i,(a,b,v) in enumerate(rows(n,p)):
        w=u.pop(i,F(0));assert w>=0
        total+=2*v*w;cost+=w*b
        for j,c in a:s[j]=s.get(j,F(0))+w*c
    assert not u and total>0
    return (cost-sum(map(abs,s.values())))/total

def search():
    n=10;known={}
    def opt(ds):
        ds=sorted(set(ds))
        for d in ds:
            if d not in known:known[d]=solve(n,{d:1})
        p={d:F(known[d]['price']) for d in ds}
        print('size',len(ds),flush=True)
        sol=discovery(n,p)
        sel=sorted(set(int(i)//512 for i in sol['dual']))
        print('estimate',sol['price'],float(F(sol['price'])),'support',len(sel),flush=True)
        return [ds[i] for i in sel],sol
    active,sol=opt(seed())
    rng=random.Random(134)
    for step in range(1):
        near=set()
        for d in active:
            for i in range(1,n-1):
                for k in sorted(set([1,2,d[i]-1,d[i]+1,n-i])):
                    if 1<=k<=n-i:near.add(d[:i]+(k,)+d[i+1:])
        pool=sorted(near-set(active))
        rng.shuffle(pool)
        for pos in range(0,len(pool),1000):
            nxt,cand=opt(active+pool[pos:pos+1000])
            if F(cand['price'])<F(sol['price']):continue
            active,sol=nxt,cand
            remap=sorted(set(int(i)//512 for i in sol['dual']))
            dual={str(remap.index(int(i)//512)*512+int(i)%512):u for i,u in sol['dual'].items()}
            doc=dict(n=n,schedules=active,known=[known[d] for d in active],common={'dual':dual})
            r=lower(doc)
            print('dual lower',float(r),flush=True)
            if r>F(21848,18311):
                Path('results/ipm.json.gz').write_bytes(gzip.compress(json.dumps(doc).encode(),mtime=0))
                if r>F(1196,1000):return
if __name__=='__main__':search()
