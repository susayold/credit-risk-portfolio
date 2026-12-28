"""Small finite checks by exhaustive enumeration and independent recurrences."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import comb
from pathlib import Path
from stopping import walk,fair
import json,csv

def blocks():
    # Without schedule disclosure each fair block sign is hidden at issue.
    # Check exact fixed-schedule game via direct minimax over a signed action sum.
    count=0
    for j in range(1,5):
        for b in product(range(1,5),repeat=j):
            @lru_cache(None)
            def val(i,x):
                if i==j:return F(abs(x))
                m=b[i];outcomes=list(range(-m,m+1,2))
                l=val(i+1,x-m);r=val(i+1,x+m)
                action=(r-l)/(2*m)
                assert abs(action)<=1
                assert max(val(i+1,x+v)-v*action for v in outcomes)==(l+r)/2
                return (l+r)/2
            assert val(0,0)==F(sum(abs(sum(x*y for x,y in zip(b,s))) for s in
                                  product((-1,1),repeat=j)),2**j)
            count+=1
    for n in range(1,13):
        for c in [F(11,10),F(6,5),F(13,10)]:
            A=B=0
            for bits in product([-1,1],repeat=n):
                v=0
                for t,s in enumerate(bits,1):
                    v+=s
                    if v*v>=t*c*c:break
                A+=abs(v);B+=fair(t)
            assert A/B==walk(n,c)
    return count
def capped(seq,h):
    c=0
    for q in seq:
        c=min(h,c+1-q)
        if c<0:return False
    return True
def reductions():
    count=0
    for n in range(1,7):
        for q in product(range(4),repeat=n):
            for h in range(4):
                ok=capped(q,h)
                assert ok==all(sum(q[i:j])<=j-i+(h if i else 0)
                               for j in range(1,n+1) for i in range(j))
                if ok:
                    c=0;total=0
                    for v in q:
                        credit=min(1,h+v-c)
                        assert 0<=credit<=1
                        c=min(h,c+1-v);total+=credit-v
                        assert 0<=total==c<=h
                count+=1
    assert not capped((2,0),1) # symmetric tolerance 1 around unit income
    return count
def phase():
    count=0
    for n,k,h in product(range(1,65),range(1,17),[F(0),F(1,3),F(1),F(5,2),F(19),F(87)]):
        b=min(h,n)
        B2=min(b*b*k,b*n)
        budget=1
        while budget**2<max(min(n*n,n*k),B2):budget*=2
        if budget<k or budget<h:
            assert n<=budget
        else:
            N=budget**2//k
            if budget**2<h*h*k:N=min(N,budget**2//h)
            assert N>=n and k*N<=budget**2 and min(h*h*k,h*N)<=budget**2
        count+=1
    return count
def separation():
    with open('results/separation.csv','w') as f:
        w=csv.writer(f);w.writerow(['n','T','Gamma_upper','skip_lower','ratio_lower'])
        for n in [4,16,64,256,1024,4096]:
            w.writerow([n,n**3,2*n**1.5,n**2/2,n**.5/4])
def threshold():
    count=0
    for m in (F(201,100),F(9,4),F(5,2),F(3),F(8),F(10),F(13)):
        a=min(F(1),(m-2)/8)
        for j in range(-10,11):
            r=2*a+j*a/10;p=1/(2+r)
            assert (1+a)/p<=m
            for rate in (1-a,F(1),1+a):
                x=rate/p
                assert p*x==rate and (1-2*p)*x==r*rate
                count+=1
    return count
if __name__=='__main__':
    separation()
    result=dict(block_profiles=blocks(),ledger_profiles=reductions(),threshold_identities=threshold(),phase_profiles=phase())
    print(result)
    Path('results/exact.json').write_text(json.dumps(result,indent=2)+'\n')
