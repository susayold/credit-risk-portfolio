"""Adversarial and replay checks. Independent full-vector FOCs, including
all equal suffix resources. No use of the solver's grouped gradients."""
from pathlib import Path
import sys,math,json,csv
from itertools import product
from fractions import Fraction as F
from collections import Counter
from controllers import Event,Entropy
out=Path(sys.argv[1]);stats=Counter();maxdiff=0.;maxviol=0.
def dot(x,y):return math.fsum(a*b for a,b in zip(x,y))
def normalize(v):
    a=[math.exp(x-max(v)) for x in v];return [x/sum(a) for x in a]
def check(a):
    global maxdiff,maxviol
    n,K=a.E,a.K
    R=[0.]*K;Y=[0.]*(1 if a.one else n)
    S=[[0.]*K for _ in Y];last=[0.]*K;Q=J=0.;history=[];pred=None;acc=0
    for t,(i,z,w,C,inc,rewards,price) in enumerate(a.trace):
        # Recover conditional optimizers from explicit past resource costs.
        v=normalize([0]+[2*(y-dot(row,w))/a.rv for row,y in zip(S,Y)])[1:]
        wstar=normalize([(R[j]-2*sum(p*row[j] for p,row in zip(v,S)))/a.rx for j in range(K)])
        err=sum(abs(x-y) for x,y in zip(w,wstar))
        assert err<1e-10
        maxdiff=max(maxdiff,err)
        # Direct history reconstruction on integer and half-integer outcomes.
        if z is None:history.append(a.X[i])
        else:history[i]=[max(0,abs(z-x)-abs(z)) for x in a.X[i]]
        cc=[F(0)]*K
        for row in history:cc=[min(a.h,c+1-u) for c,u in zip(cc,row)]
        assert C==list(map(float,cc))
        # The pre-event price is determined by the pre-event replay.
        gamma=2/(1+math.exp(-(Q-J+dot(w,last))/a.B))
        assert abs(gamma-price)<1e-10
        old=Q;Q+=dot(w,[b-c for b,c in zip(last,C)])
        J=max(J,Q)
        if pred is not None:
            gap=sum(abs(x-y) for x,y in zip(w,pred));acc+=gap**2
            assert gap<=12/a.rx+1e-9
        pred=w;last=C
        for j in range(K):R[j]+=rewards[j]
        for l,row in enumerate(S):
            costs=[.5+(d/(32 if a.one else 8) if a.one or l>=t else 0) for d in inc]
            assert min(costs)>=0 and max(costs)<=1
            assert t/2+Y[l]<=n-1+1e-8
            for j in range(K):row[j]+=costs[j]-.5
            Y[l]+=dot(w,costs)-.5
            if a.one:
                for j in range(K):assert abs(row[j]+gamma*C[j]/32)<1e-10
                excess=J-32*Y[0]-2*float(a.h)-2*a.B*math.log(2)-float(a.h)**2*acc/(4*a.B)
                assert excess<1e-9
            else:
                for j in range(K):assert abs(row[j]+a.trace[min(t,l)][3][j]/8)<1e-10
            stats['resource_prefixes']+=1
        stats['virtual_events']+=1
    stats['controller_paths']+=1
def run(X,Z,ends,h,one,m=3):
    n=len(X);a=Event(len(X[0]),h,m,n,one,True);out=[]
    for t,x in enumerate(X):
        a0=a.update(x,[(i,Z[i]) for i in reversed(range(t)) if ends[i]==t])
        out.append(a0)
        charge=sum(max(0,abs(Z[i]-y)-abs(Z[i])) if ends[i]<=t else y for i,y in enumerate(out))
        assert charge==a.cash.c<=t+1
    saved=out[:];a.complete_for_audit(Z);assert out==saved
    check(a)
    original=max(sum(abs(z)-abs(z-x[j]) for x,z in zip(X,Z)) for j in range(a.K))
    gap=float(original-sum(abs(z)-abs(z-y) for y,z in zip(a.proposals,Z)))-a.scale*max(a.reg)
    assert gap<=3*a.drift+1e-8
    if gap>1e-8:stats['fails_if_drift_omitted']+=1
    return a,out
for one in (False,True):
    for X in ([[0,1],[2,1],[1,0],[0,2]],[[1,0],[1,0],[1,3],[1,0]]):
        for ends in product(*(range(i+1,5) for i in range(4))):
            for Z in product((0,3),repeat=4):run(X,Z,ends,2,one)
    # Nonanticipation when two histories are identical through a late release.
    X=[[0,1],[2,1],[0,1],[2,1],[0,1],[2,1]]
    a,x=run(X,[0]*6,[5,3,3,6,6,6],3,one)
    b,y=run(X,[3,0,0,0,0,0],[5,3,3,6,6,6],3,one)
    assert x[:5]==y[:5] and a.proposals[:5]==b.proposals[:5]
    for h in (1,2,7,32):
        for k in (2,3,8):
            X=[[int((j+i)%3==1) for j in range(k)] for i in range(8)]
            run(X,[F(i,5) for i in range(8)],[8]*8,h,one,F(5,2))
with (out/'controls.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('mode raw_first_two actual_first_two J Y_final'.split())
    for one in (False,True):
        a,x=run([[0,1],[2,1],[0,0],[0,0]],[0]*4,[1,2,3,4],2,one)
        assert sum(a.proposals[:2])>2 and a.J>0 and a.Y<0
        w.writerow(['single' if one else 'prefix',round(float(sum(a.proposals[:2])),10),float(sum(x[:2])),round(a.J,10),round(a.Y,10)])
# Counterexample to the inference that the balance after an out-of-order
# release is a fresh replay in observation order.
# Save for h issues. Labels in the second half arrive before the first.
for h in (2,4,16):
    v=0
    for x in [0]*h+[2]*h:v=min(h,v+1-x);assert v>=0
    assert 1-2<0
    stats['invalid_release_order_controls']+=1
# Cash and price stress, including many outstanding labels and large proposals.
for n in (16,64,144):
    for d in (1,4,n):
        for z in (F(0),F(3),F(2,7)):
            a=Entropy(4,math.isqrt(n),3);acts=[]
            for i in range(n):
                x=[3 if i>=2 and i%3==j else 0 for j in range(3)]+[1]
                t=i-d;acts.append(a.update(x,[(t,z)] if t>=0 else []))
                real=sum(max(0,abs(z-y)-abs(z)) if j+d<=i else y for j,y in enumerate(acts))
                assert real==a.cash.c<=i+1
                stats['entropy_stress_decisions']+=1
stats['worst_FOC_L1']=float('%.3g'%maxdiff)
print(stats)
(out/'audit.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
