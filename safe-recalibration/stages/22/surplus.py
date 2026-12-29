"""Two-block source. Exhaust binary prefix trees and merge tail states by
signed sum, keeping the least source gain. Decimal diagnostics plus a separate
rational lower certificate independent of simulation and random seeds."""
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
from itertools import product
from math import factorial
from pathlib import Path
from functools import lru_cache
import sys,json
getcontext().prec=60
tol=D('1e-48')
def rate(size,n):return (8*D(size).ln()/n).sqrt()/6
def bound(size,n):return (n*D(size).ln()/2).sqrt()
def check(n):
    h=D(2);rho=4*h/(4*h+3)
    # New Hedge against two distinct columns after the wait.
    eta=rate(2,3*n)
    @lru_cache(None)
    def response(d):return 1/(1+(-eta*d).exp())
    @lru_cache(None)
    def tail(length):
        states={0:D(0)};worst=D(0)
        for _ in range(length):
            nxt={}
            for d,pay in states.items():
                for sign in (-1,1):
                    nxt[d+sign]=min(nxt.get(d+sign,D('Infinity')),pay+sign*response(d))
            states=nxt
            worst=max(worst,max(max(0,d)-v for d,v in states.items()))
        assert worst<=6*bound(2,3*n)+tol
        return states
    count=waits=0;maximum=D('-Infinity');worst_wait=0
    for bits in product((-1,1),repeat=n):
        # Three cyclic columns, one zero representative of two expert paths,
        # and the internal switching rule.
        scores=[0]*5;H=D(0);balance=[D(0)]*5
        for i,y in enumerate(bits):
            x=[3*int(i>=2 and j==i%3) for j in range(3)]+[0,3*int(i>=2)]
            w=[(rate(5,n)*a).exp() for a in scores]
            H+=sum(a*y*b for a,b in zip(x,w))/sum(w)
            scores=[s+a*y for a,s in zip(x,scores)]
            for j,b in enumerate(x[:-1]+[0]):
                assert b<=1+balance[j]
                fee=b*(y<0);c=min(h,balance[j]+1-fee)
                cost=D('0.5')+(balance[j]-c)/(8*h)
                assert rho*cost<=D('0.5') and (D(b*y)+3)/6<=3*cost
                balance[j]=c
        assert H+6*bound(5,n)+tol>=max(scores)
        G=max(scores[:4])
        L=int(max(D(0),H-G))
        assert 0<=L<=3*n and L>=H-G-1
        if L:waits+=1
        worst_wait=max(worst_wait,L)
        for d,pay in tail(3*n-L).items():
            # The wait contributes at most L to the unit-action comparator.
            # Its worst outcome is +1 for every waiting round.
            comp=max(0,G+L+d)
            enc=(comp+12*n-rho*(12*n+H+pay))/6
            assert enc<=bound(5,n)+bound(2,3*n)+4*n*(1-rho)+tol
            maximum=max(maximum,enc)
        assert G+L>=H-1
        count+=2**(3*n)
    return dict(n=n,first_histories=2**n,represented_binary_paths=count,
                wait_histories=waits,max_wait=worst_wait,max_encoded_regret=str(maximum.quantize(D('0.000001'))))
# No rounded logs are needed. The exponential partial sum proves log(5)<1.61.
assert sum(F(161,100)**i/factorial(i) for i in range(10))>5
assert F(244949,100000)**2>6 and F(8973,100)**2>8050
cert=10000*(5-2*F(244949,100000))-7-6*F(8973,100)
assert cert>464
rows=[check(n) for n in (5,7,10)]
report=dict(decimal_precision=getcontext().prec,tolerance=str(tol),prefix_trees=rows,
            analytic=dict(n=10000,T=40000,h=200,m=3,K=5,strict_lower_bound=str(cert)))
print(report)
(Path(sys.argv[1])/'surplus.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
