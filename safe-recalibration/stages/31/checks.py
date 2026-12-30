"""Exact regression checks of hypotheses. These are separate from Lean."""
import sys, json, re, csv
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import isqrt
from collections import defaultdict,Counter
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
count=Counter()
def law(T,h,mode,weights,limit):
    W=list(product(range(2),repeat=T))
    ids=range(len(W))
    raw=[1 if weights==0 else 1+sum((i+1)*a for i,a in enumerate(z))+4*(z[-1]==z[0]) for z in W]
    p=[F(a,sum(raw)) for a in raw]
    ends=[[min(T,i+(1 if mode==0 else (1+(2*z[i]+i)%4) if mode==1 else T)) for i in range(T)] for z in W]
    def avg(v):return sum((a*b for a,b in zip(p,v)),F())
    def cond(v,groups):
        r=[None]*len(W)
        for g in groups.values():
            a=sum(p[w]*v[w] for w in g)/sum(p[w] for w in g)
            for w in g:r[w]=a
        return r
    def info(t):
        g=defaultdict(list)
        for w in ids:g[tuple((i,W[w][i]) for i in range(t) if ends[w][i]<=t)].append(w)
        return g
    # A hidden capped process with a future-dependent column choice.
    # This tests the abstract stopped recursion, not the entire expert game.
    B=[[h] for _ in W]
    for w,z in enumerate(W):
        for i,v in enumerate(z):
            fee=F((2+int(z[-1]==v))*v,2)
            B[w].append(min(h,max(F(0),B[w][-1]+1-fee)))
    X=[F(0)]*len(W);M=X.copy();Z=[h]*len(W);used=X.copy();charges=F()
    def V(m,x,z):return m*m-2*x*m+2*x*x-2*z*z
    for t in range(T):
        g,g1=info(t),info(t+1)
        b=[a[t+1] for a in B]
        old,new=cond(b,g),cond(b,g1)
        D=[];beta=[];cost=[];mix=[]
        for w in ids:
            k=int(used[w]<limit)
            d=k*(new[w]-old[w]);drift=k*(Z[w]-old[w]);c=max(F(),drift)
            D.append(d);beta.append(drift);cost.append(c)
            x,m,z=X[w],M[w],Z[w]
            X[w]+=d;M[w]=max(m,X[w]);Z[w]+=d-drift
            used[w]+=abs(drift)+F(1,7)
            mix.append((4*x-2*m-4*(z-drift))*d)
            assert 0<=Z[w]<=h and V(M[w],X[w],Z[w])<=V(m,x,z)+mix[-1]+4*h*c
            if d!=0:count['nonzero_innovations']+=1
            if not k and t>0 and limit>0:count['after_stop']+=1
            count['path_steps']+=1
        for a in g.values():
            assert sum(p[w]*D[w] for w in a)==0
            assert len(set(beta[w] for w in a))==1
            count['history_atoms']+=1
        assert avg(mix)==0
        charges+=avg(cost)
        assert avg(M)**2<=avg([v*v for v in M])<=8*h*charges
        count['stopped_prefix_bounds']+=1
    count['finite_laws']+=1
for params in product((4,6),(F(0),F(1,3),F(2)),range(3),range(2),(F(),F(2,5),F(10))):
    law(*params)
# Negative control. Keeping just the positive value of a fair innovation
# cannot be decided on the single pre-decision atom.
assert sum(F(1,2)*d*int(d>0) for d in (-1,1))==F(1,2)
count['future_stop_bias']=1
# Nonconvex failure of a prior-to-pure-policy inference.
# For losses (-1,1) and (1,-1) the smaller expectation is never positive.
arms=[(-1,1),(1,-1)]
assert all(max(a)>0 for a in arms)
for t in range(101):
    p=F(t,100)
    assert min(p*a+(1-p)*b for a,b in arms)<=0
    count['nonconvex_prior_grid']+=1
for b in [1,2,3,17,63,257,1024]:
    for m in [1,2,3,15,129,2**127]:
        for x in [0,1,2,2**10+1,2**128+9,2**513]:
            for delta in [-1,0,1]:
                a=max(0,x*x*b+delta)*m*m
                r=isqrt(a//b);r+=int(r*r*b<a)
                assert a<=r*r*b and (r==0 or (r-1)**2*b<a)
                count['roots']+=1
for n,k,L in product((1,3,7,11),(1,3,5),(3,9,63,127)):
    num,den=0,1
    for i in range(n):
        u,v=0,1
        for j in range(k*n):
            a=(-1)**(i+j)*(2**L-1)
            b=2**L-1-(i+j)%3
            u,v=u*b+a*v,b*v
            assert max(abs(u),v).bit_length()<=1+(j+1)*(L+1)
        num,den=num*v+den*u,den*v
        assert max(abs(num),den).bit_length()<=1+(i+1)*(2+k*n*(L+1))
        count['unreduced_ledger_checks']+=1
for name,prefix in [('manuscript',''),('extended','extended_')]:
    s=Path(name+'.tex').read_text()
    keys={k for a in re.findall(r'\\cite[pt]?(?:\[.*?\])?\{([^}]+)\}',s) for k in a.split(',')}
    bib=re.findall(r'\\bibitem.*?\]\{([^}]+)\}',s)
    refs=list(csv.DictReader(open(prefix+'references.csv')))
    assert len(keys)==len(bib)==len(refs) and keys==set(bib)=={a['key'] for a in refs}
    labels=re.findall(r'\\label\{([^}]+)\}',s)
    assert len(labels)==len(set(labels)) and set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s))<=set(labels)
    count[name+'_references']=len(keys)
(out/'checks.json').write_text(json.dumps(count,sort_keys=True,indent=2)+'\n')
print(count)
