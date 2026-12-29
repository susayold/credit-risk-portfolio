"""Independent binary path audit. Uses no research policy code."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import sqrt,log,exp,floor,fsum
from random import Random
from pathlib import Path
import csv,json,sys
out=Path(sys.argv[1])
q=1/sqrt(6)
b=1/q
def path(n,bits,new,controls=None):
    # Five or six internal strategies, last is the switcher.
    h=sqrt(4*n);rho=4*h/(4*h+3);k=5+new
    s=[0]*k;c=[0]*(k-1);H=A=R=0;small=3
    rate=sqrt(8*log(k)/n)/6
    for i,bad in enumerate(bits):
        x=[0]*4
        if i>=2:x[i%3]=3
        if new:x.append(min(b,c[-1]+1))
        x.append(3 if i>=2 else 0)
        mx=max(s)
        w=[exp(rate*(j-mx)) for j in s]
        mass=fsum(w)
        y=fsum(u*v for u,v in zip(w,x))/mass
        small=min(small,rho*y)
        H+=(1-2*bad)*y
        if new:
            a=x[-2]
            if controls is not None:
                for lam in controls:
                    action=min(a,rho*y+lam*(3-rho*y))
                    # Charge the true fee after release. Learner has no cap.
                    assert action<=controls[lam][0]+1+1e-7
                    controls[lam][0]+=1-bad*action
                    controls[lam][1]+=(1-2*bad)*action
            r=bad*(b-a);R+=r
            C=min(h,c[-1]+1-bad*a)
            assert (C-h)**2<=(c[-1]+1-b*bad-h)**2-2*h*r+1e-8
            A+=(1-2*bad)*a
        for j,u in enumerate(x):
            s[j]+=(1-2*bad)*u
            if j==k-1:continue
            assert u<=c[j]+1+1e-10
            c[j]=min(h,c[j]+1-u*bad)
        assert rho*(0.5+y*bad/(8*h))<=.5+1e-12
    G=max(s[:-1]);L=floor(max(0,H-G))
    assert G>=0 and 0<=L<=3*n and G+L>=H-1-1e-7
    assert H>=max(s)-6*sqrt(n*log(k)/2)-1e-6
    assert G-H+L<=max(0,G-H)+1e-6
    if new:assert small>0 and G>=A
    return G,H,L,A,R,small

# Exact independent distribution of a rational clipped walk at q=2/5.
# Forward mass times accumulated reflection, including paths merged by the cap.
def exact(n,h):
    prob=F(2,5); target=1/prob
    states={F(0):(F(1),F(0))}
    for t in range(n):
        nxt=defaultdict(lambda:[F(0),F(0)])
        for c,(p,S) in states.items():
            for X,w in ((1,prob),(0,1-prob)):
                r=X*max(0,target-c-1)
                a=c+1-X*target
                y=min(h,a+r)
                assert 0<=y<=h and (y-h)**2<=(a-h)**2-2*h*r
                nxt[y][0]+=w*p;nxt[y][1]+=w*(S+p*r)
        states=nxt
    assert sum(p for p,S in states.values())==1
    assert sum(S for p,S in states.values())<=h/2+n*(target-1)/(2*h)
    return len(states)
stats={'paths':0,'waits':0,'positive_waits':0,'exact_walk_states':0,'exact_walk_cases':0}
for n in (3,6,9,12):
    for new in (False,True):
        totals=[0]*5
        for bits in product([0,1],repeat=n):
            G,H,L,A,R,small=path(n,bits,new)
            p=q**sum(bits)*(1-q)**(n-sum(bits))
            for j,u in enumerate((H,G,L,A,R)):totals[j]+=p*u
            stats['paths']+=1;stats['waits']+=int(L>0);stats['positive_waits']+=int(new and L>0)
            for lam in (0,.1,.5,.9,1):
                h=sqrt(4*n);s=(1-lam)*(1-(4*h/(4*h+3))/4) if new else 1
                assert G-A+s*L>=(1-s)*(G-A)+s*(H-A-1)-1e-10
        H,G,L,A,R=totals
        assert H>=3*(1-2*q)*(n-2)-6*sqrt(n*log(5+new)/2)-1e-8
        if new:
            assert R<=h/2+n*(b-1)/(2*h)
            assert abs(A-(b-2)*(n-R))<1e-8
for n in (3,12,32,100):
    for h in (F(1,2),F(1),F(5,3),F(2),F(7,2),F(11),F(20)):
        stats['exact_walk_states']+=exact(n,h);stats['exact_walk_cases']+=1
for n in (128,512,2048):
    G,H,L,A,R,small=path(n,[0]*n,True)
    assert L>0 and small>0
    stats['all_good_positive_wait_'+str(n)]=L
print(stats)
(out/'enumeration.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
# One causal decoder per lambda. Tail outcomes are one. Evaluate the
# restarted two-action Hedge proposal via cumulative tail deficits.
with (out/'prior.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('n seed lambda G H wait clipped_gain reflection wait_floor theoretical_lower decoder_regret'.split())
    for n in (10000,40000):
        h=sqrt(4*n);rho=4*h/(4*h+3)
        deficit=[0.]
        for i in range(3*n):
            w1=1/(1+exp(-sqrt(8*log(2)/(3*n))*.75*i/6))
            deficit.append(deficit[-1]+1-rho*(.25+.75*w1))
        for seed in range(23000,23016):
            rng=Random(seed)
            controls={lam:[0.,0.] for lam in (0,.5,.9,.99,1)}
            G,H,L,A,R,_=path(n,(rng.random()<q for i in range(n)),True,controls)
            assert abs(controls[1][1]-A)<1e-6 and L>0
            for lam,(cash,earned) in controls.items():
                s=(1-lam)*(1-rho/4)
                lb=s*((5-2*b)*n-7-6*sqrt(n*log(6)/2))-(1-s)*(b-2)*(h/2+n*(b-1)/(2*h))
                regret=G-earned+s*L+(1-lam)*deficit[3*n-L]
                assert regret>=(1-s)*(G-earned)+s*(H-earned-1)-1e-6
                w.writerow([n,seed,lam,round(G,6),round(H,6),L,round(A,6),round(R,6),round(s*L,6),round(lb,6),round(regret,6)])
