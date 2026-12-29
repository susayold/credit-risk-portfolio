"""Audit the original stage-15 executable, without using its ledger to form the test oracle."""
import sys, json
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction as F
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'15'))
from near import Near
C=Counter();rng=Random(1616)
def simulate(e,r,z,x):
    m=2+e
    n=len(r)
    L=Near(len(x[0]),m)
    fees=[];charges=[];P=[];dual=[]
    for t in range(n):
        release=[(i,z[i]) for i in reversed(range(t)) if r[i]==t]
        prev=sum(fees[i] if r[i]<=t else charges[i] for i in range(t))
        act,use,u,lam=L.update(x[t],release)
        assert abs(t+1-prev-m)<1e-8 or (use==(t+1-prev>=m))
        assert 0<=act<=max(x[t])+1e-8 and 0<=lam<=m
        assert abs(L.cash-prev-act)<1e-7 and prev+act<=t+1+1e-7
        g=lambda a:abs(z[t])-abs(z[t]-a)
        fee=max(0,-g(act));y=use*(fee-1)
        assert use*g(u)-g(act)+lam*y<=e*e/8+1e-8
        charges.append(act);fees.append(fee);P.append(use);dual.append(y)
        if not use:
            assert t+1-m-1e-8<=sum(P)+sum(dual)+m*sum(r[j]>t for j in range(t))
        C['simultaneous']+=int(len(release)>1)
        C['plays']+=int(use)
    C['inputs']+=1; C['issues']+=n
    return charges
for e in [0,1/4096,1]:
    m=2+e
    n=5
    for r in product(*[range(i+1,n+1) for i in range(n)]):
        for z in product([0,m],repeat=n):simulate(e,r,z,[[m,m/2]]*n)
C['exhaustive']=C['inputs']
for n in [30,89]:
    for power in [1/8,1/4,1/3,1/2]:
        e=n**(-power);m=2+e
        for _ in range(16):
            z=[rng.random()*m if rng.randrange(2) else 0 for i in range(n)]
            r=[min(n,i+1+int(6*(z[(i+2)%n]/m))) for i in range(n)]
            x=[[m,0,(i%3)*m/2] for i in range(n)]
            a=simulate(e,r,z,x)
            u=n//2
            assert a[:u]==simulate(e,r[:u],z[:u],x[:u])
            C['suffix_checks']+=1
# independent reflection check, with rational arithmetic
for L,h,ep,lag in product([4,16,64],[1,8,32,128],[F(1,32),F(1,2),F(1)],[1,3,18,128]):
    m=2+ep;eta=ep/8
    if eta*L>h/4:continue
    import math
    A=2*m*min(2*L,lag)+math.isqrt(L)
    old=target=0;actions=[];X=[]
    for t in range(2*L):
        cap=F(0)
        for i,v in enumerate(actions):
            cap=min(h,cap+1-v*(X[i] or i+lag>t))
            assert cap>=0
        u=1-eta if t<L else 1+eta
        v=u*(2+eta*(2 if t<L else F(9,4)))
        a=min(v,cap+1);bad=rng.randrange(3)>0
        lost=bad*(v-a)
        before=old-target+u-bad*v
        old=min(h,old+1-bad*a);target+=1-u
        if A<=h-eta*L:
            assert (old-target-A)**2<=(before-A)**2-A*lost
            C['reflection_steps']+=1
        if lost:assert old<=m*min(lag,2*L)
        actions.append(a);X.append(bad)
    C['windows']+=1
print(C)
Path('results/attack.json').write_text(json.dumps(C,sort_keys=True,indent=2)+'\n')
