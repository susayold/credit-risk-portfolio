"""Check an overlap certificate and attack the untrimmed prediction rule."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import sqrt
from collections import Counter
from pathlib import Path
import json,csv

@lru_cache(None)
def f(lengths):
    return F(sum(abs(sum(x*y for x,y in zip(s,lengths))) for s in product([-1,1],repeat=len(lengths))),2**len(lengths))
def cliques(r):
    # choose first expiring slot and group every live interval containing it
    todo=set(range(len(r)));a=[]
    while todo:
        t=min(r[i] for i in todo)-1
        c={i for i in todo if i<=t}
        todo-=c;a.append(len(c))
    return tuple(a)
def run(r,s,A):
    total=0;pay=0;b=0
    for t,v in enumerate(s):
        live=sum(r[i]>t and t-i<=A for i in range(t))
        b+=2*live+1
        known=sum(s[i] for i in range(t) if r[i]<=t and r[i]-i<=A+1)
        pred=min(1,max(-1,known/sqrt(2*b)))
        pay+=pred*v;total+=v
    lost=sum(j-i>A+1 for i,j in enumerate(r))
    return abs(total)-pay,b,lost
C=Counter()
for n in range(1,7):
    for r in product(*[range(i+1,n+1) for i in range(n)]):
        lens=cliques(r)
        ispart=all(r[i]==r[i+1] or r[i]==i+1 for i in range(n-1))
        cert=False
        for A in (1,n):
            for s in product([-1,1],repeat=n):
                R,b,lost=run(r,s,A)
                assert R<=sqrt(2*b)+2*lost+1e-9
                C['checks']+=1
            if f(lens)>=lost and 2*b<=4*(f(lens)-lost)**2:
                cert=True
                C['plain_nonpartitions' if A==n else 'cutoff_nonpartitions']+=int(not ispart)
        C['schedules']+=1
        C['partitions']+=int(ispart)
        C['certified_nonpartitions']+=int(cert and not ispart)
        if ispart:assert cert
# T=q^2, q early unreleased signs, long alternating section and positive suffix.
rows=[]
for q in [16,64,256,1024]:
    T=q*q;L=q*int(sqrt(q))
    # Only the q early signs are delayed. Alternating signs have nonpositive payoff.
    # On last L issues b >= q*T for q >= 16, signed feedback equals suffix position - 1.
    assert (q*q+ (T-L-q+1)*(2*q+1))>=q*T
    # bound 2R >= q+L - L/2, 2V <= q+sqrt(T-q) <= 2q
    lower=F(2*q+L,4*q)
    B=q*q;known=0;pay=0
    for t in range(q,T):
        B+=2*q+1
        sign=1 if t>=T-L or (t-q)%2==0 else -1
        pay+=sign*max(-1,min(1,known/sqrt(2*B)))
        known+=sign
    R2=q+L-pay
    assert R2/(2*q)>=lower
    rows.append((T,q,L,str(lower),round(R2/(2*q),6)))
with open('results/price.csv','w') as h:
    w=csv.writer(h,lineterminator='\n');w.writerow(['T','pending','suffix','rigorous_ratio_lower','numeric_2R_over_2q']);w.writerows(rows)
print(C,rows)
Path('results/price.json').write_text(json.dumps(C,sort_keys=True,indent=2)+'\n')

# Attack every cutoff A(T) with a two-case analytic family. Only suffix payoff can be positive.
with open('results/all_cutoffs.csv','w') as h:
    w=csv.writer(h,lineterminator='\n')
    w.writerow(['n','T','split','overlap_prefix','small_A_ratio_lower','large_A_ratio_lower'])
    for n in range(2,66,2):
        q=n*n;B=n**4;T=n**6
        past=(q-1)*(q*q+(B-q)*(2*q+1))
        assert past>=B*B
        assert (B+1)*n*n<=2*T
        assert (q-1)*q*q<=T
        assert B*n*n==T
        w.writerow([n,T,B,past,str(F(n,2)),str(F(n,4))])
