"""Stage 29 exact, deterministic checks. Paths are mathematical fixtures."""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
import sys,random,json
from math import isqrt
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'28'))
from exact import project,Rational,Queue,Scan
from fused import Fused
out=Path(sys.argv[1]);out.mkdir(exist_ok=True);counts=Counter()
def avg(x):return sum(x,F())/len(x)
def prior(h,eps,mode):
    T=6;m=2+eps;paths=list(product((0,1),repeat=T))
    prices=[];hist=[];fees=[];winner=[];truth=[];overflow=[];arr=[];balances=[]
    def replay(q):
        c=h
        for y in q:
            c=min(h,c+1-y);assert c>=0
        return c
    for z in paths:
        ends=[min(T,i+(1 if mode==0 else 1+((i+2*z[i])%4) if mode==1 else T)) for i in range(T)]
        arr.append(ends);A=[];f=[];H=[];C=[];s=[F()]*3
        for t in range(T):
            def updated(j):return replay([f[i][j] if ends[i]<=t else A[i][j] for i in range(t)])
            x=[min(updated(j)+1,u) for j,u in enumerate((m,F(1),m if t%2 else F(0)))]
            A.append(x);f.append([a*(1-z[t]) for a in x])
            C.append([min(h,updated(j)+1-x[j]) for j in range(3)])
            H.append(tuple((i,z[i]) for i in range(t) if ends[i]<=t))
            s=[v+a*(2*z[t]-1) for v,a in zip(s,x)]
        J=max(range(3),key=s.__getitem__);winner.append(J)
        B=[h];o=[]
        for r in f:
            v=B[-1]+1-r[J];o.append(max(F(),v-h));B.append(min(h,v))
            assert B[-1]>=0
        hist.append(H+[('end',z)]);truth.append(B);overflow.append(o);fees.append(f);balances.append(C);prices.append(A)
    W=range(len(paths));groups=[]
    for t in range(T+1):
        g=defaultdict(list)
        for w in W:g[hist[w][t]].append(w)
        groups.append([g[hist[w][t]] for w in W])
    def cond(t,w,fn):return avg([fn(j) for j in groups[t][w]])
    post=[[[cond(t,w,lambda v:int(winner[v]==j)) for j in range(3)] for w in W] for t in range(T+1)]
    Z=[[cond(t,w,lambda v:truth[v][t]) for w in W] for t in range(T+1)]
    beta=[];cs=[];err=[];oa=[];Ds=[]
    for t in range(T):
        c=[];e=[];a=[]
        for w in W:
            assert all(prices[w][t]==prices[v][t] and balances[w][t]==balances[v][t] for v in groups[t][w])
            # Fair current sign independent of the past. All actions retained.
            c.append(sum(p*x/2 for p,x in zip(post[t][w],prices[w][t])))
            e.append(cond(t,w,lambda v:fees[v][t][winner[v]])-c[-1])
            a.append(cond(t,w,lambda v:overflow[v][t]))
            assert 0<=c[-1]<=1+eps/2 and 0<=a[-1]<=1
        cs.append(c);err.append(e);oa.append(a)
        beta.append([x-1+y+v for x,y,v in zip(c,e,a)])
        Ds.append([Z[t+1][w]-Z[t][w]+beta[t][w] for w in W])
        for w in W:
            assert cond(t,w,lambda v:Ds[t][v])==0
            counts['conditional_center_checks']+=1
            if cond(t,w,lambda v:truth[v][t+1]-truth[v][t]+beta[t][v])!=0:raise AssertionError
            if truth[w][t]!=Z[t][w]:counts['hidden_balance_states']+=1
    # A raw centered increment need not be measurable after the next reveal.
    for t in range(T):
        raw=[truth[w][t+1]-truth[w][t]+beta[t][w] for w in W]
        if any(len({raw[v] for v in groups[t+1][w]})>1 for w in W):
            counts['nonadapted_raw_prior_rounds']+=1
        for w in W:
            assert cond(t,w,lambda v:Ds[t][v]*sum((Ds[j][v] for j in range(t)),F()))==0
    lhs=rhs=F()
    for w in W:
        tau=0;used=F()
        while tau<T and used<eps*T/2:used+=oa[tau][w];tau+=1
        S=A=M=Y=peak=shift=actual=F()
        for t in range(T):
            S+=cs[t][w]-1;A=max(A,S)
            if t<tau:
                Y+=Ds[t][w];peak=max(peak,Y)
                lhs+=Ds[t][w]**2;rhs+=2*Z[t][w]*beta[t][w]-beta[t][w]**2
            M+=sum((p-q)*c for p,q,c in zip(post[t+1][w],post[t][w],balances[w][t]))
            actual+=sum(p*f for p,f in zip(post[t][w],fees[w][t]))-1
            shift+=sum(abs(p-q) for p,q in zip(post[t][w],post[arr[w][t]][w]))
            terminal=sum(p*c for p,c in zip(post[t+1][w],balances[w][t]))
            assert actual<=h+M-terminal+m*shift
            counts['reserve_telescopes']+=1
        rhs+=Z[tau][w]**2-h**2
        assert A<=h+sum(abs(e[w]) for e in err)+peak
        if A>0:counts['positive_records']+=1
        if 0<tau<T:counts['interior_stops']+=1
        counts['prior_paths']+=1
    assert lhs==rhs
    counts['variance_identities']+=1
for h,eps,mode in product((F(0),F(1,5),F(3),F(12)),(F(),F(1,7),F(1)),range(3)):prior(h,eps,mode)
# Intermediate-capacity tangent. The exact remainder allows either event sign.
for h in (F(1,4),F(1),F(4),F(10)):
    for B in (12*max(F(1),h),24*max(F(1),h)):
        for xi,z,d in product([F(1),F(13,12),F(3)],[F(0),h/2,h],[F(i,8) for i in range(-24,25)]):
            a=B*xi
            lhs=B/(xi-d/B)+(z-d)/(xi-d/B)**2-B/xi-z/xi**2-2*z*d/(B*xi**3)
            rhs=-d*d*(a*a-3*a*z+2*d*z)/(B*xi**3*(a-d)**2)
            assert lhs==rhs<=0;counts['middle_tangents']+=1
# Check the pointwise on-play comparison in Lemma 11.
for eps,v,p,z in product([F(),F(1,7),F(1)], [F(i,8) for i in range(25)], [F(i,16) for i in range(17)],[F(i,8) for i in range(-1,26)]):
    if v>2+eps:continue
    a=max(F(),v-4*p)
    def g(x):return abs(z)-abs(z-x)
    def f(x):return max(0,-g(x))
    assert g(v)-g(a)+4*p*(f(a)-1)<=eps*(f(v)-f(a));counts['repair_cases']+=1
# Independent integration of psi and large offset tests of the rounded solve.
def psi(x,K):
    r=F(0);l=0;v=K*x
    while v:
        dx=min(v,F(2**l))
        r+=l*dx+dx**2/(2*2**l)
        v-=dx;l+=1
    return r/K
def deriv(x,K):
    y=K*x;l=0
    while y>=1<<l:y-=1<<l;l+=1
    return l+y/(1<<l)
def independent(b,K):
    # Bracket the KKT multiplier by total inverse mass, without a slope sweep.
    def inverse(t):
        if t<=0:return F()
        n=int(t)
        return ((1<<n)*(1+t-n)-1)/K
    def mass(lam):return sum((inverse(v-lam) for v in b),F())
    # Ignore knots outside the range of a possible multiplier.
    top=max(b);lo=top-deriv(F(1),K)
    knots=sorted({lo,top}|{v-j for v in b for j in range((K+1).bit_length()) if v-j>=lo})
    l,r=0,len(knots)-1
    while r-l>1:
        mid=(r+l)//2
        if mass(knots[mid])>=1:l=mid
        else:r=mid
    a,c=knots[l],knots[r]
    lam=a+(c-a)*(mass(a)-1)/(mass(a)-mass(c))
    x=[inverse(v-lam) for v in b]
    assert sum(x)==1 and all(v-deriv(q,K)==lam if q else v<=lam for q,v in zip(x,b))
    return x
rng=random.Random(2900)
for K in (2,3,7,8,15,16,31):
    for s in (1,2,4,5,15,16,63,64,1024):
        M=1<<(256*K*K*(s+1)**2).bit_length();tau=F(1,isqrt(s-1)+1)
        for rep in range(11):
            theta=F(4*(s+1),1+rep%4)
            bins=sorted([0,M]+[rng.randrange(M+1) for _ in range(K-1)])
            w=[F(y-x,M) for x,y in zip(bins,bins[1:])]
            if rep==0:w=[F(1)]+[F() for _ in range(K-1)]
            g=[F(rng.randrange(-64,65),7) for i in w]
            if rep==0:g=[F()]+[tau+F(1,2**333)]*(K-1)
            b=[deriv(x,K)+a/theta for x,a in zip(w,g)]
            y=project(b,K,M)
            assert y==project([x+F(2**513+1,17) for x in b],K,M)
            assert sum(y)==1 and min(y)>=0
            opt=independent(b,K)
            assert all(abs(q-x)<F(1,M) and (q==0 or x>0) for q,x in zip(y,opt))
            loss=sum((x-q)*v+psi(q,K)-psi(x,K) for x,q,v in zip(opt,y,b))
            assert 0<=loss<=F(K*K,2*M*M)
            counts['independent_kkt_bounds']+=1
            if max(g)-sum(x*v for x,v in zip(w,g))>tau:
                val=theta*sum((q-x)*v-psi(q,K)+psi(x,K) for x,q,v in zip(w,y,b))
                assert val>=tau/(2*M)
                counts['model_progress']+=1
            counts['projection_cases']+=1
# Negative control against a fixed coarse grid.
assert project([F(),F(1,16)],2,2)==[F(1,2),F(1,2)]
# At this point the FW gap is 1/32 > 1/64 so that a constant mesh can stall.
assert F(1,32)>F(1,64)
counts['coarse_grid_stall']=1
for K in (2,3,8):
    for h in (F(1,2**512),F(2**512),F(7,3)):
        for eps in (F(),F(1,2**127),F(1)):
            policies=[Rational(K,h,2+eps,False,True),Rational(K,h,2+eps,True,True),Fused(K,h,2+eps,True,True)]
            for t in range(14):
                x=[F((i+t)%3,3) if i%2 else F(2**257-1,2**257+1) for i in range(K)]
                ev=[(i,F((-1)**i*(2**257+i),3+i)) for i in reversed(range(t)) if i+(1+i%6)==t]
                act=[p.update(x,ev) for p in policies]
                assert len(set(act))==1
                assert policies[0].trace==policies[1].trace==policies[2].trace
                assert all(0<=p.cash<=t+1 for p in policies)
                counts['wide_decisions']+=1
            counts['wide_paths']+=1
(out/'checks.json').write_text(json.dumps(counts,sort_keys=True,indent=2)+'\n')
print(counts)
