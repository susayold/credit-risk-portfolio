"""Exact primal/dual certificates with sign symmetry and sparse LPs.
The verifier uses only the standard library. Histories index actions up to complement.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import gzip, json, sys, time
def schedules(n):
    return list(product(*(range(1,n-i+1) for i in range(n))))
def rows(n,ds):
    # signed actions x=2a-1, regret (|sum s|-sum s*x)/2. Fix s0=+1 by symmetry.
    H={}
    for d in ds:
        for tail in product((-1,1),repeat=n-1):
            y=(1,)+tail
            a=[]
            for t in range(1,n):
                known=[(i+d[i],i) for i in range(t) if i+d[i]<=t]
                if not known:continue
                sign=y[known[0][1]]
                h=(t,tuple((u,i,y[i]*sign) for u,i in known))
                a.append((H.setdefault(h,len(H)),y[t]*sign))
            yield a,abs(sum(y)),ds[d]
def solve(n,ds):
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
    verify(n,ds,result)
    return result
def verify(n,ds,doc):
    x=list(map(F,doc['x']));r=F(doc['price']);Z=F(0);s=[F(0)]*len(x)
    assert all(abs(z)<=1 for z in x)
    u={int(i):F(v) for i,v in doc['dual'].items()}
    cost=F(0)
    for j,(a,b,p) in enumerate(rows(n,ds)):
        assert b-sum(x[i]*c for i,c in a)<=2*r*p
        if j in u:
            w=u.pop(j);assert w>=0
            Z+=2*p*w;cost+=w*b
            for i,c in a:s[i]+=w*c
    assert not u and Z==1 and cost-sum(map(abs,s))==r,(r,Z,cost-sum(map(abs,s)))
    return r
def check(n,doc):
    assert len(doc['known'])==len(schedules(n))
    ds={d:verify(n,{d:1},sol) for d,sol in zip(schedules(n),doc['known'])}
    r=verify(n,ds,doc['hidden'])
    print('T',n,'schedules',len(ds),'rows',len(ds)*2**(n-1),'price',r,'support',len(doc['hidden']['dual']),flush=True)
    return r
def run(n,build):
    f=Path('results')/('price%d.json.gz'%n)
    if build:
        known=[solve(n,{d:1}) for d in schedules(n)]
        ds={d:F(sol['price']) for d,sol in zip(schedules(n),known)}
        print('Solving hidden',n,flush=True)
        doc=dict(known=known,hidden=solve(n,ds))
        f.write_bytes(gzip.compress(json.dumps(doc,separators=(',',':')).encode(),mtime=0))
    return check(n,json.loads(gzip.decompress(f.read_bytes())))
if __name__=='__main__':
    for n in range(1,int(sys.argv[1])+1):run(n,'--build' in sys.argv)
