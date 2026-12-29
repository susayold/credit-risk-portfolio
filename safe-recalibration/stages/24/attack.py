"""Independent path tests for Thm 18. No earlier-stage imports."""
from decimal import Decimal as D,getcontext
from itertools import product
from math import comb
from fractions import Fraction as F
from pathlib import Path
import json,sys,random
getcontext().prec=48
out=Path(sys.argv[1]);eps=D('1e-36')
b=D(6).sqrt();q=1/b;p=b-2
stats=dict(paths=0,long=0,positive_waits=0,comparisons=0,reflections=0)
def check(bits):
    n=len(bits);h=D(4*n).sqrt();rho=4*h/(4*h+3)
    rate=(8*D(6).ln()/n).sqrt()
    # Multiplicative update on rewards. Independently maintain six
    # strategies, virtual expert balances and expected coded reward.
    w=[D(1)]*6;score=[D(0)]*6;C=[D(0)]*5;H=R=D(0)
    for i,bad in enumerate(bits):
        x=[D(0)]*6
        if i>=2:x[(i-2)%3]=x[5]=D(3)
        x[4]=min(b,C[4]+1)
        loss=bad*(b-x[4]);R+=loss;stats['reflections']+=int(loss>0)
        free=C[4]+1-bad*b
        assert all(x[j]<=1+C[j]+eps for j in range(5))
        old=C[:]
        C=[min(h,c+1-bad*u) for c,u in zip(old,x)]
        assert min(C)>=-eps and (C[4]-h)**2+2*h*loss<=(free-h)**2+eps
        gains=[(1-2*bad)*v for v in x]
        weights=[a/sum(w) for a in w]
        assert rho*sum(a*u for a,u in zip(weights,x))>0
        cost=[D('.5')+(c-d)/(8*h) for c,d in zip(old,C)]
        cost.append(cost[(i-2)%3] if i>=2 else cost[0])
        assert rho*sum(a*u for a,u in zip(weights,cost))<=D('.5')+eps
        H+=sum(a*u for a,u in zip(weights,gains))
        score=[s+v for s,v in zip(score,gains)]
        w=[a*(rate*(g+3)/6).exp() for a,g in zip(w,gains)]
    G=max(score[:-1]);L=int(max(0,H-G))
    assert 0<=L<=3*n and G>=0 and G+L>=H-1-eps
    assert max(score)-H<=6*(n*D(6).ln()/2).sqrt()+eps
    assert G-H+D('.75')*L<=max(0,G-H)+eps
    for lam in [D(0),D('.90'),D('.99'),1-1/h,D(1)]:
        s=(1-lam)*(1-rho/4)
        assert G+s*L+eps>=(1-s)*G+s*(H-1)
        stats['comparisons']+=1
    stats['positive_waits']+=int(L>0)
    return H,G,R
for n in (3,5,8,10):
    EA=EG=ER=EH=D(0)
    for bits in product((0,1),repeat=n):
        H,G,R=check(bits)
        prob=q**sum(bits)*(1-q)**(n-sum(bits))
        EG+=prob*G;ER+=prob*R;EH+=prob*H
        stats['paths']+=1
    h=D(4*n).sqrt()
    assert ER<=h/2+n*(b-1)/(2*h)
    assert EG+eps>=p*(n-ER)
    assert EH+eps>=3*(1-2*q)*(n-2)-6*(n*D(6).ln()/2).sqrt()
for n in (128,512,1024):
    for j in range(8):
        rng=random.Random(2430+j)
        check([int(rng.random()<float(q)) if j else 0 for i in range(n)])
        stats['long']+=1
# Exact positive part of the sign sum and conservative constants for a
# common mixture prior, independent of lambda and the decoder's coins.
for r in range(1,201):
    gain=F(3*sum(comb(r,k)*max(0,2*k-r) for k in range(r+1)),2**r)
    assert gain**2>=F(3*r,4)
assert F(63,64)*F(1,4)-F(12,64)>F(1,20)
assert F(3,4)*F(1,10)/64>F(1,1000)
stats['fair_walk_lengths']=200
(out/'attack.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
print(stats)
