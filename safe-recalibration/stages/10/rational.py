"""Solve with HiGHS, reconstruct certificates, verify independently over Q."""
from fractions import Fraction as F
from itertools import product
from scipy.optimize import linprog
import numpy as np,json
def histories(d,y):
    return [tuple((j+d[j],int(y[j])) if j+d[j]<=t else None for j in range(t)) for t in range(len(d))]
def game(ds):
    H={};rows=[]
    for d,price in ds.items():
        for y in product([0,1],repeat=4):
            a={H.setdefault(h,len(H)):1-2*bit for h,bit in zip(histories(d,y),y)}
            rows.append((a,max(0,2*sum(y)-4),price))
    return len(H),rows
def solve(ds):
    n,rows=game(ds)
    A=np.zeros((len(rows),n+1));rhs=[]
    for i,(a,k,v) in enumerate(rows):
        for j,x in a.items():A[i,j]=x
        A[i,n]=-v;rhs.append(-k)
    res=linprog([0]*n+[1],A_ub=A,b_ub=rhs,bounds=[(0,1)]*n+[(0,None)],method='highs')
    assert res.success
    def r(x):return str(F(float(x)).limit_denominator(100000))
    return dict(value=r(res.fun),actions=list(map(r,res.x[:-1])),weights={int(i):r(-w) for i,w in enumerate(res.ineqlin.marginals) if w < -1e-9})
def verify(ds,cert):
    n,rows=game(ds)
    x=list(map(F,cert['actions']));v=F(cert['value'])
    assert len(x)==n and all(0<=a<=1 for a in x)
    for a,k,p in rows:assert k+sum(c*x[j] for j,c in a.items())<=v*p
    norm=F(0);cost=F(0);s=[F(0)]*n
    for i,w in cert['weights'].items():
        w=F(w);assert w>=0 and 0<=int(i)<len(rows)
        a,k,p=rows[int(i)];norm+=w*p;cost+=w*k
        for j,c in a.items():s[j]+=w*c
    assert norm==1 and cost+sum(min(t,0) for t in s)==v
    return v
def schedules():
    return list(product(range(1,5),range(1,4),range(1,3),[1]))
def check(doc):
    assert len(doc['known'])==24
    prices={d:verify({d:F(1)},cert) for d,cert in zip(schedules(),doc['known'])}
    x=verify(prices,doc['hidden'])
    assert x==F(7,6)
    print('T=4, exact certificate',x,'known prices',sorted(set(prices.values())))
if __name__=='__main__':
    import sys
    p='results/exact4.json'
    if '--build' in sys.argv:
        known=[solve({d:F(1)}) for d in schedules()]
        prices={d:F(k['value']) for d,k in zip(schedules(),known)}
        doc=dict(known=known,hidden=solve(prices))
        check(doc)
        with open(p,'w') as f:json.dump(doc,f,indent=2)
    with open(p) as f:check(json.load(f))
