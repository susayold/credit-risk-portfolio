"""Supplementary exact checks and adversarial cash streams."""
import sys,csv,json
from pathlib import Path
from math import sqrt
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import numpy as np
from joint import Joint
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'16'))
from posterior import stream,check,cnt
rng=Random(171717)
counts=Counter()
for ep in map(F,['0','1/256','1/4','1']):
    m=2+ep
    for i,j in product(range(33),repeat=2):
        u=m*i/32;mu=F(j,8);a=max(0,u-mu)
        for z in (-1,0,a/2,a,(a+u)/2,u/2,u,m):
            g=lambda v:abs(z)-abs(z-v)
            f=lambda v:max(0,-g(v))
            assert g(u)-g(a)+mu*(f(a)-1)<=ep*(f(u)-f(a))
            counts['exact_wrapper']+=1
# Unequal atom probabilities by multiplicity. Zero-weight continuations require no oracle
# calls on new histories. Their feasibility is tested separately on the common policy.
for T in [5,9]:
    for h,e in product(map(F,['0','1/8','1','4','20']),map(F,['0','1/257','1/4','1'])):
        rows=[]
        for j in range(7):
            bits=[rng.randrange(2) for _ in range(T)]
            for _ in range([1,1,1,2,3,5,8][j]):
                rows.append(stream(T,h,2+e,bits,j%5))
        check(rows,T,h,e)
# Full initial expert capital is allowed by the phase lemma. Save and burn
# profiles with identical experts remove any dependence on numerical tie-breaking.
rows=[]
for T,ep,h,kind in product((48,96),(.25,.5,1.),(4,9,20,32),range(4)):
    K=8
    if h>=ep*T:continue
    m=2+ep;model=Joint(K,h,ep,T)
    fees=[];releases=[];y=[];mu=[];act=[];virt=[];play=[];z=[];xs=[]
    priced=0;shrunken=0
    for t in range(T):
        bal=h
        for i in range(t):
            bal=min(h,bal+1-(fees[i] if releases[i]<=t else xs[i]))
            assert bal>=-1e-8
        outcome=0 if (kind==0 or t%14<8) else m
        x=min(bal+1,m) if outcome==0 else min(1.,bal+1)
        lag=[1,1,4,1+(t%3)][kind]
        z.append(outcome);xs.append(x);fees.append(x if outcome==0 else 0);releases.append(t+lag)
        a=model.update([x]*K,[(i,z[i]) for i in range(t) if releases[i]==t])
        v=model.virtual
        y.append(int(model.play)*((a if not outcome else 0)-1))
        mu.append(model.mu);play.append(int(model.play));virt.append(v);act.append(a)
        priced+=int(model.play and model.mu>0)
        shrunken+=int(model.play and a<v-1e-10)
        assert sum(act[i] for i in range(t+1) if releases[i]>t or not z[i])<=t+1+1e-7
        if model.play and model.mu>0:assert sum(y[:-1])>=-2*m*model.peak-1e-7
    counts['stress_positive']+=priced;counts['stress_shrink']+=shrunken
    counts['stress_cases']+=1;counts['stress_issues']+=T
    rows.append([T,ep,h,kind,model.kind,priced,shrunken,T-sum(play),round(max(mu),7)])
assert counts['stress_shrink']>0
with open('results/stress.csv','w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow('T epsilon h pattern regime priced shrunk skipped max_price'.split());w.writerows(rows)
# A repeated prefix with previously zero prior probability, varying all later labels.
for first in (0,1,2,3,4):
    for part in product([0,1],repeat=first):
        for rest in product([0,1],repeat=5-first):
            seq=part+rest
            # immediate feedback, known prefix on support; extension plays zero at first unseen history
            cash=0
            for i in range(5):
                a=min(2, i+1-cash) if not any(seq[first:i]) else 0
                assert cash+a<=i+1
                cash+=a*(1-seq[i])
            counts['extension_examples']+=1
# Braverman direct-charge obstruction. a and b are conversion scale and baseline.
for T in [8,64,512]:
    for h,b,a in product([1,2,T//2],map(F,['1/64','1/4','1/2']),map(F,['1/8','1/2','1'])):
        for D in [b*h/2,b*h,b*T,2*b*T]:
            alpha=a*T/(4*(b*T+D))
            eta=min(1/b,alpha)
            assert eta*D/a>=F(h,10)
            counts['price_obstruction']+=1
out=dict(cash_and_reduction=dict(counts),unequal_priors=dict(cnt))
print(out)
Path('results/stress.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
