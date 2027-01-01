"""Exact, deterministic probes for stage 33. Standard library only."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,comb
import json
from collections import Counter
c=Counter()
def bits(x):
    return max(abs(x.numerator).bit_length(),x.denominator.bit_length())
def mesh(x,D):
    a=x.numerator*D**2;b=x.denominator
    y=isqrt(a//b)
    y+=int(y*y*b<a)
    assert y*y*b>=a and (y==0 or (y-1)**2*b<a)
    return F(y,D)
def upper(n):return 1<<n.bit_length()
def cap(name,x):
    c[name]=max(c[name],x)
def restart(t,k,end):
    D=upper(512*k*t*t)
    delta=F(1,16*t)
    def evaluate(p):
        g=[F(0)]*t
        val=0
        for i,e in enumerate(end):
            u=k*sum(p[i:e])+delta
            z=1/(u*(1+u)**3)
            cap('max_root_input_bits',bits(z))
            val+=mesh(u/(1+u),D)
            a=F(k,2)*mesh(z,D)
            for j in range(i,e):g[j]+=a
        return val,g
    p=[F(1,t)]*t; expo=0; passes=0
    while True:
        val,g=evaluate(p)
        j=g.index(max(g))
        gap=g[j]-sum(a*b for a,b in zip(g,p))
        if gap<=F(1+isqrt(t-1),4):break
        v=[int(i==j)-a for i,a in enumerate(p)]
        d=0
        while True:
            u=[a+b/(1<<d) for a,b in zip(p,v)]
            val2,g2=evaluate(u)
            if sum(a*b for a,b in zip(g2,v))>=gap/2:break
            d+=1
            assert d<=20*t.bit_length()+20
        # Lower bound on actual gain by directed mesh rounding.
        assert val2-F(t,D)-val >= gap/(3*(1<<d))
        p=u;expo+=d;passes+=1
        assert sum(p)==1 and min(p)>=0 and all((t<<expo)%a.denominator==0 for a in p)
        c['restart_transfers']+=1
        cap('max_dyadic_exponent',expo)
        cap('max_coordinate_bits',max(map(bits,p)))
        assert passes<=20000
    cert=min(t,F(3,2)*(val+gap+F(1,64)))
    assert cert**2>=min(t*t,k*t)
    if all(e==t for e in end):assert cert==t
    if all(e==i+1 for i,e in enumerate(end)):assert cert**2<=9*k*t
    c['restart_solves']+=1
for t in range(2,6):
    for e in product(*(range(i+1,t+1) for i in range(t))):
        for k in range(1,t):restart(t,k,e)
for t in (8,16,32):
    for k in (1,2,4):
        for ends in [[i+1 for i in range(t)],[t]*t,
              [t if i%4==0 else i+1 for i in range(t)],
              [min(t,i+1+(7*i*i+3)%t) for i in range(t)]]:
            restart(t,k,ends)
# Replay plus record updates in the two regimes on unreduced-denominator inputs.
def account(N,K,L,small):
    eps=F(1,2);h=eps*N*(F(1,4) if small else F(3,4))
    M=upper(512*K*(N+1)**3)
    q=[2**L-(i%17)-1 for i in range(N*K+N)]
    a=[[F((q[K*i+j]*2)//3+(i+j)%5,q[K*i+j]) for j in range(K)] for i in range(N)]
    z=[F(q[K*N+i]//4,q[K*N+i]) for i in range(N)]
    fee=lambda b,y:max(0,b-2*max(y,0))
    end=[min(N,i+1+(N-1-i)%5) for i in range(N)]
    P=h.denominator
    for d in q:P*=d
    Y=J=cash=0;ws=[];scalar=0
    def observe(i):return [fee(b,z[i]) for b in a[i]]
    def record(x):
        nonlocal Y,J
        Y+=x;J=max(Y,J)
        for s in (Y,J):
            assert P*M%s.denominator==0 and abs(s.numerator)<=2*N*(N+3)*P*M
            cap('max_record_bits',bits(s))
    for t in range(N):
        for i in range(t):
            if end[i]==t:record(sum(w*(v-b) for w,b,v in zip(ws[i],a[i],observe(i))))
        C=[h]*K
        for i in range(t):
            C=[min(h,v+1-b) for v,b in zip(C,observe(i) if end[i]<=t else a[i])]
        assert all(P%x.denominator==0 for x in C)
        p=[M//K]*K;p[t%K]+=M-sum(p)
        p[(t+1)%K]+=t;p[t%K]-=t
        w=[F(x,M) for x in p];ws.append(w)
        u=sum(b*x for b,x in zip(a[t],w))
        if small:
            v=u;inc=sum(x*(y-min(h,y+1-b)) for x,y,b in zip(w,C,a[t]))
        else:
            B=12*max(1,mesh(eps*h*N,1))
            r=B/(B+J-Y)
            alpha=2*sum(x*y for x,y in zip(w,C))*r**3/B
            v=(1-eps*alpha/2)*u;inc=u-1
        action=max(0,v-4*F(t%3,64))
        record(inc)
        cash+=fee(action,z[t]);scalar+=fee(action,z[t])-1
        cap('max_action_bits',bits(action));cap('max_sum_bits',max(bits(cash),bits(scalar)))
        c['record_issues']+=1
for args in product((6,12,24),(4,6),(9,31,97),(False,True)):account(*args)
# Per-block exact best response to a known sign conditional on first action.
# Endpoints suffice for the linear objective on each monotonicity chamber.
for n in range(2,11):
    for start,s in product((0,1),(-1,1)):
        best=max(s*sum(x)-n*sum(abs(u-v) for u,v in zip(x,x[1:]))
                 for x in ((start,)+v for v in product((0,1),repeat=n-1)))
        assert best==s*n*start
        c['variation_blocks']+=1
# Symmetric deletion counts per group. Enumerate how many long issues are removed.
for n in range(2,6):
    for ds in product(range(2*n+1),repeat=n):
        if sum(ds)<n*n/2:
            active=sum(d<=n for d in ds)
            assert 2*active>=n
            m=active*n
            num=sum(max(0,2*j-m)*comb(m,j) for j in range(m+1))
            assert 12*num*num>=m*4**m
        c['deletion_profiles']+=1
# Negative control for replacing endpoint distances by path length.
assert abs(0-0)==0 and sum(abs(x-y) for x,y in [(0,1),(1,0)])==2
print(json.dumps(c,indent=2,sort_keys=True))
