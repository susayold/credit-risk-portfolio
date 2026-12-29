"""Replay the middle-regime certificate from actions and advice only.
Uses the closed-form minimum over all suffixes instead of the ledger tree.
"""
from pathlib import Path
import sys,json
from collections import Counter
from math import exp,sqrt
from random import Random
from joint import Joint,UpperOnly
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'15'))
from near import Prefix

stats=Counter()
rng=Random(1718)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
dist=lambda a,b:sum(abs(x-y) for x,y in zip(a,b))
def check(N,k,e,h,pattern):
    K=2**k
    A=Joint(K,h,e,N)
    assert A.kind=='middle'
    B=8*max(1,sqrt(e*h*N));m=2+e
    z=[rng.choice([0,m,m,m/3]) for i in range(N)]
    r=[min(N,[i+1,6*(1+i//6),N,i+rng.randint(1,N),i+1+int(5*z[i]/m)][pattern]) for i in range(N)]
    actions=[];X=[];weights=[];prices=[]
    Y=J=0.;charge=[];mov=cost=gap=actual=0.;pottot=B+h
    def bal():
        y=[0.]*K;low=y.copy()
        for v in reversed(charge):
            for j in range(K):
                y[j]+=1-v[j]
                low[j]=min(low[j],y[j])
        return [h+d for d in low]
    def pot(w):
        return J+exp((Y-J)/B)*(B+dot(w,bal()))
    for s in range(N):
        batch=[(i,z[i]) for i in range(s) if r[i]==s]
        old=charge.copy()
        for i,_ in batch:charge[i]=[max(0,abs(x-z[i])-abs(z[i])) for x in X[i]]
        x=[min(1+b,rng.choice([0,m,m,m,1])) for b in bal()]
        charge=old
        a=A.update(x,batch);actions.append(a)
        X.append(x);w=list(A.w)
        if s:
            delta=exp((Y-J)/B)*(dot(w,bal())-dot(weights[-1],bal()))
            mov+=delta;pottot+=delta
        weights.append(w)
        assert abs(pot(w)-pottot)<1e-7
        for i,out in batch:
            p=exp((Y-J)/B)*dot(w,bal())/B
            f=[max(0,abs(v-out)-abs(out)) for v in X[i]]
            val=dot(weights[i],f)-dot(weights[i],X[i])
            before=pot(w)
            charge[i]=f;Y+=val
            change=pot(w)-before
            assert change<=p*val+m*dist(w,weights[i])+1e-7
            gap+=m*dist(w,weights[i])+abs(val)*abs(p-prices[i])
            cost+=prices[i]*val;pottot+=change
            stats['refunds']+=1
        p=exp((Y-J)/B)*dot(w,bal())/B
        assert abs(p-A.alpha)<1e-7
        prices.append(p)
        before=pot(w);charge.append(x)
        val=dot(w,x)-1;Y+=val;J=max(J,Y)
        cost+=p*val;change=pot(w)-before
        pottot+=change
        assert change<=p*val+1e-7
        assert J<=B+h+mov+cost+gap+1e-7
        actual+=dot(w,[max(0,abs(v-z[s])-abs(z[s])) for v in x])-1
        assert actual<=Y+1e-7
        assert sum(v if r[j]>s else max(0,abs(v-z[j])-abs(z[j])) for j,v in enumerate(actions))<=s+1+1e-7
        stats['issues']+=1
    stats['streams']+=1
for N in (12,30,54):
    for k in [2,3]:
        for e in [1/256,.5,1]:
            for pattern in range(5):check(N,k,e,.75*N*e,pattern)
# A witness against replacing upper-only clipping by symmetric clipping.
A=UpperOnly(3);B=Prefix(3)
for t in range(450):
    feedback=[] if not t else [(t-1,-1 if t<=300 else 2)]
    pa=A.step(feedback);pb=B.step(feedback)
    if pb>0 and pa==0 and t>300:
        stats['witness_issue']=t+1;stats['prior_sum']=-300+2*(t-300)
        break
assert stats['prior_sum']< -6
# Equality boundaries of the piecewise rate, including collapsed middle region
for K in [2,4,8]:
    for e in [.125,1]:
        k=K.bit_length()-1
        for h in [0,32*e/k,32*e]:
            A=Joint(K,h,e,32)
            assert A.kind==('large' if h>=32*e else 'small')
            for t in range(32):A.update([1.]*K,[(t-1,0)] if t else [])
            stats['boundary_cases']+=1
print(stats)
Path('results/independent.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
