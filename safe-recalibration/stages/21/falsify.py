"""Independent adversarial checks in integer or exact fractional units. Python 3.11+."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
import sys,json
out=Path(sys.argv[1])
stats=Counter()
def gain(z,a):
    return abs(z)-abs(z-a)

# At a released label, the bit must simultaneously dominate harm and shortfall.
def locally_possible(m,v,b,a,z):
    fee=max(0,-gain(z,a))
    diff=gain(z,v)-gain(z,a)
    return a<=b and any(fee<=x*b and diff<=(1-2*x)*(m-b) for x in [0,1])
for m in (16,20,24,30):
    for v,b in product(range(m+1),repeat=2):
        ref=max(0,v+b-m)
        # Try also actions larger than v. Extreme labels alone must force the action.
        possible=[]
        for a in range(m+1):
            stats['local_candidates']+=1
            if all(locally_possible(m,v,b,a,z) for z in (0,m)):
                possible.append(a)
        assert possible==[ref]
        stats['unique_pairs']+=1
        for z in range(-m,2*m+1):
            x=int(gain(z,ref)<0)
            assert ref<=min(v,b) and max(0,-gain(z,ref))<=x*b
            assert gain(z,v)-gain(z,ref)<=(1-2*x)*(m-b)
            stats['local_label_checks']+=1
# Counterexamples for plausible substitutions, all at m=3.
assert not locally_possible(3,2,2,min(2,2),0)
assert not locally_possible(3,2,2,F(4,3),0)
assert not locally_possible(3,2,2,0,3)
# Mild negative slope cannot be assigned a dominating bit at the forced action 1.
assert all(not(F(1,2)<=x*2 and -F(1,2)<=(1-2*x)) for x in (0,1))
stats['negative_controls']=4

def schedules(n):
    return product(*(range(i+1,n+1) for i in range(n))) # zero-based release, n=censored

# Only integer units. Six credits per round. Real stream includes ties, outside
# outcomes, nonmaximal proposals, zero proposals and withheld negative labels.
def paths(r,m):
    opts=((0,-1),(m,0),(m,m+4),(m-3,1),(m-4,m//2),(m,3))
    n=len(r)
    def visit(t,history):
        if t==n:
            stats['deterministic_paths']+=1
            return
        cap=6*(t+1)
        real=binary=0
        for i,(a,h,b,x) in enumerate(history):
            visible=r[i]<=t
            real+=h if visible else a
            binary+=x*b if visible else b
        # Same causal policy for all schedules. No look-ahead to r[t].
        b=min(m,cap-binary)
        assert b>=0 and 0<=real<=binary
        for v,z in opts:
            a=max(0,v+b-m)
            g=gain(z,a)
            h=max(0,-g)
            x=int(h>0)
            assert real+a<=binary+b<=cap and h<=b*x
            assert gain(z,v)-g<=(1-2*x)*(m-b)
            stats['deterministic_edges']+=1
            visit(t+1,history+[(a,h,b,x)])
    visit(0,[])
for n in range(1,6):
    for r in schedules(n):
        stats['schedules']+=1
        for m in (12,15,18):
            paths(r,m)

# Attack the *old* extension separately. Construct all virtual histories
# before assigning probabilities. Fill even terminal bits, then recompute
# every earlier marginal from scratch with that final product law.
def virtual_test(r):
    m=F(3)
    n=len(r)
    table=[]
    for bits in product((0,1),repeat=n):
        bs=[]
        for t in range(n):
            cash=t+1-sum(b*(bits[i] if r[i]<=t else 1) for i,b in enumerate(bs))
            assert cash>=0
            bs.append(min(cash,m) if t!=1 else F(0))
        table.append((bits,bs))
    options=[(F(3),F(1,7)),(F(0),F(-1)),(F(13,5),F(6)),(F(3),F(0))]
    for stream in product(options,repeat=n):
        means=[]; q={}; real=[]; loss=F(0)
        def assign(t):
            for i in range(t):
                if r[i]==t:
                    q[i]=real[i][1]/means[i] if means[i] else F(0)
                    assert 0<=q[i]<=stream[i][0]/m
        def mass(bits):
            p=F(1)
            for i,x in enumerate(bits):
                prob=q.get(i,F(0))
                p*=prob if x else 1-prob
                if not p:break
            return p
        for t,(v,z) in enumerate(stream):
            assign(t)
            b=sum(mass(bits)*bs[t] for bits,bs in table)
            means.append(b)
            a=v*b/m
            real.append((a,max(0,-gain(z,a))))
            loss+=gain(z,v)-gain(z,a)
        assign(n)
        probs=[mass(bits) for bits,bs in table]
        assert sum(probs)==1
        total=0
        for t in range(n):
            mean=fee=charged=0
            for p,(bits,bs) in zip(probs,table):
                if not p: continue
                mean+=p*bs[t]; fee+=p*bs[t]*bits[t]
                charged+=p*sum(bs[i]*(bits[i] if r[i]<=t else 1) for i in range(t+1))
                total+=p*(m-bs[t])*(1-2*bits[t])
            assert mean==means[t] and fee==real[t][1]
            assert sum(real[i][int(r[i]<=t)] for i in range(t+1))<=charged<=t+1
        assert loss<=total
        stats['product_paths']+=1
for n in range(1,5):
    for r in schedules(n):virtual_test(r)
print(stats)
(out/'falsify.json').write_text(json.dumps(stats,indent=2,sort_keys=True)+'\n')
