"""Restricted games only. A certified lower bound for the unrestricted price."""
import sys,json,itertools,gzip
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'11'))
from prices import solve,verify,rows
def discovery(n,ds):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix
    I=[];J=[];V=[];rhs=[];v=[]
    for i,(a,b,p) in enumerate(rows(n,ds)):
        for j,c in a:I.append(i);J.append(j);V.append(-c)
        rhs.append(-b);v.append(-2*float(p))
    m=len(rhs);k=max(J,default=-1)+1
    mat=coo_matrix((V+v,(I+list(range(m)),J+[k]*m)),shape=(m,k+1))
    ans=linprog(np.r_[np.zeros(k),1.],A_ub=mat,b_ub=rhs,bounds=[(-1,1)]*k+[(0,None)],method='highs')
    assert ans.success,ans.message
    def rat(a):return str(F(float(a)).limit_denominator(100000))
    result=dict(price=rat(ans.fun),x=list(map(rat,ans.x[:-1])),dual={str(i):rat(-u) for i,u in enumerate(ans.ineqlin.marginals) if u< -1e-9})

    return result

def check(doc):
    n=doc['n'];ds=[tuple(d) for d in doc['schedules']]
    assert len(ds)==len(set(ds))==len(doc['known'])
    for d in ds:assert len(d)==n and all(1<=v<=n-i for i,v in enumerate(d))
    p={d:verify(n,{d:F(1)},sol) for d,sol in zip(ds,doc['known'])}
    return verify(n,p,doc['common'])
def search(n):
    known={}
    def optimize(ds):
        ds=sorted(set(ds))
        for d in ds:
            if d not in known:known[d]=solve(n,{d:1})
        p={d:F(known[d]['price']) for d in ds}
        print('searching',n,len(ds),flush=True)
        sol=discovery(n,p)
        sel=sorted(set(int(i)//2**(n-1) for i in sol['dual']))
        print('ratio',sol['price'],'active',len(sel),flush=True)
        return [ds[i] for i in sel],sol
    ds=[(1,)+d for d in itertools.product(*(sorted({1,min(j,2),j}) for j in range(n-1,0,-1)))]
    active,sol=optimize(ds)
    for _ in range(5):
        near=set(active)
        for d in active:
            for i in range(n-1):
                for k in range(1,n-i+1):near.add(d[:i]+(k,)+d[i+1:])
        new,s=optimize(near)
        if F(s['price'])<=F(sol['price']):break
        active,sol=new,s
    _,sol=optimize(active)
    doc=dict(n=n,schedules=active,known=[known[d] for d in active],common=sol)
    try:print(check(doc),active)
    except AssertionError:
        # Optimal basic actions can have very large denominators. Retain only
        # a valid dual lower witness when the full exact solution fails.
        u=doc['common']['dual']
        doc['common']={'dual':u}
        print('dual only',lower(doc),active)
    Path('results/subset%d.json.gz'%n).write_bytes(gzip.compress(json.dumps(doc).encode(),mtime=0))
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
        for j,c in a.items():s[j]=s.get(j,F(0))+w*c
    assert not u and total>0
    return (cost-sum(map(abs,s.values())))/total
if __name__=='__main__':
    if len(sys.argv)>1:search(int(sys.argv[1]))
    else:
        for f in sorted(Path('results').glob('subset*.json.gz')): 
            doc=json.loads(gzip.decompress(f.read_bytes()))
            print(f,check(doc) if 'x' in doc['common'] else lower(doc))
