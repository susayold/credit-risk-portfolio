"""Build reference gradients, interval histories and replays directly from
saved trajectories. No imports of earlier audit code. Exact arithmetic."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
from collections import Counter
from random import Random
from pathlib import Path
import sys,json,policy,importlib.util
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('previous',P/'../22/policy.py')
previous=importlib.util.module_from_spec(spec);spec.loader.exec_module(previous)
c=Counter()
def root(x,M):
    r=isqrt(int(x*M*M))
    return F(r+int(r*r<x*M*M),M)
def derivative(v,a):
    return v*(abs(v)+2*a)/(abs(v)+a)**2
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mag(a,z):return abs(z)-abs(z-a)
def check7():
    # Check the local rational-distance Taylor bound in the two branches.
    for K in (2,3,8):
        for x,y,u in product([F(i,8) for i in range(9)],repeat=3):
            for alpha in (F(1,256),F(1,3),F(1),F(9,8)):
                a=alpha*(u+F(1,K))
                def val(z):return (z-u)**2/(abs(z-u)+a)
                gap=val(y)-val(x)-derivative(x-u,a)*(y-x)
                assert 0<=gap<=2*abs(y-x)
                assert gap*min(1,alpha)*(x+y+F(2,K))<=4*(y-x)**2
                c['coordinate_tests']+=1
def check9():
    # Generate decisions independently for the rational scalar version.
    n=5;M=2**18;m=3
    for ends in product(*(range(i+1,n+1) for i in range(n))):
        for vals in product((-3,3),repeat=n):
            U=F(0);p=[];E=[];peak=0;G=[];inc=[]
            for s in range(n):
                peak=max(peak,sum(r>s for r in ends[:s+1]))
                W=sum(min(1,root(sum(E[i:min(r,s-1)]),M)) for i,r in enumerate(ends))
                theta=root(F(s+1),M)+W;cap=theta+m*peak+2
                inc.append(sum(v for r,v in zip(ends,vals) if r==s))
                raw=U+inc[-1];U=min(cap,max(-cap,raw))
                widths=[(p[i],root(F(1,i+1)+sum(E[i:]),M)) for i in range(s)
                        if ends[i]>s and sum(E[i:])<1]
                def H(x):return sum(derivative(x-y,w) for y,w in widths)
                def A(x):return U+m*H(x)-theta*x
                l,r=F(0),F(1)
                if A(l)<=0:x=l
                elif A(r)>=0:x=r
                else:
                    for _ in range(64):
                        x=(l+r)/2
                        if abs(A(x))*(1+isqrt(s))<=1:break
                        if A(x)>0:l=x
                        else:r=x
                    else:raise AssertionError
                assert max(A(x)*(1-x),-A(x)*x)*(1+isqrt(s))<=1
                if U!=raw:
                    c['discards']+=1;assert x==int(raw>0)
                G.append((U,H(x)))
                if s:E.append((x-p[-1])**2)
                p.append(x)
            p.append(p[-1])
            movement=sum(abs(p[i]-p[r]) for i,r in enumerate(ends))
            lin=sum(h*(p[i+1]-p[i]) for i,(u,h) in enumerate(G))
            W=sum(min(1,root(sum(E[i:r]),M)) for i,r in enumerate(ends))
            assert movement<=lin+10*W+2*root(F(n),M)+F(n,M)
            for v in range(n+1):
                issue=sum(vals[:v])-dot(vals,p)
                release=sum(inc[:v])-dot(inc,p)
                assert issue<=release+2*m*peak+m*movement
                assert release<=2*cap+sum(u*(p[i+1]-p[i]) for i,(u,h) in enumerate(G))
                c['prefix_tests']+=1
            c['scalar_paths']+=1
def run(seed,N,h,e,K,lib):
    rng=Random(seed); q=lib.BitPolicy(K,h,e,N);m=2+e;M=q.M
    S=getattr(q,'S',None);k=K.bit_length()-1
    w=[];actions=[];X=[];E=[];Z=[];Y=J=F(0)
    ends=[min(N,i+rng.choice((1,1,2,3,6,N))) for i in range(N)]
    for s in range(N):
        # Each expert spends up to 2.5 after two savings issues,
        # or at most one when capacity is too low.
        x=[F(rng.randrange(24),23) if h<2 else
           (min(m,F(5,2)+F(rng.randrange(3),17)) if s>=2 and s%3==j%3 else F(0)) for j in range(K)]
        z=rng.choice((F(0),F(-5),F(2,7),F(31,29),F(10**40),F(1,513)))
        Z.append(z)
        ev=[(i,Z[i]) for i in range(s) if ends[i]==s]
        a=q.update(x,ev[::-1]);actions.append(a)
        assert 0<=a<=max(x)
        if S:assert a*S==int(a*S)
        X.append([F(int(v*S),S) if S else v for v in x])
        def zref(i):
            return F(-((-2*Z[i]*S)//1),2*S) if S else Z[i]
        # Independent global ledger uses original outcomes.
        paid=sum(max(0,-mag(v,Z[i])) if ends[i]<=s else v for i,v in enumerate(actions))
        assert paid<=q.cash<=s+1
        # Build balances, scores and the two record increments from scratch.
        C=[h]*K;R=[F(0)]*K
        for i,row in enumerate(X):
            if i==s:prior=C[:]
            for j,u in enumerate(row):
                g=mag(u,zref(i))
                C[j]=min(h,C[j]+1-(max(0,-g) if ends[i]<=s else u))
                if ends[i]<=s and (q.kind!='large' or flags[i]):R[j]+=g/(m if q.kind=='large' else 1)
        assert q.R==R
        if s==0:flags=[]
        flags.append(q.live[s][4])
        if q.kind!='large':
            assert tuple(C)==q.C
            for i,_ in ev:Y+=dot(w[i],[max(0,-mag(v,zref(i)))-v for v in X[i]])
            Y+=dot(q.w,[a-b for a,b in zip(prior,C)]) if q.kind=='small' else dot(q.w,X[s])-1
            J=max(Y,J)
            assert (q.Y,q.J)==(Y,J)
        W=sum(min(1,root(sum(E[i:min(r,len(E))]),M)) for i,r in enumerate(ends))
        th=root(F(s+1 if q.kind=='large' else N,k),M)+W/k
        if q.kind=='small':th+=6*e*h/(isqrt(k-1)+1)
        grad=[]
        for j,v in enumerate(q.w):
            u=1+K*v;L=0
            while u>=2:u/=2;L+=1
            H=0
            for i in range(s):
                track=sum(E[i:])
                if ends[i]>s and track<1:
                    H+=derivative(v-w[i][j],root(F(1,i+1)+track,M)*(w[i][j]+F(1,K)))
            grad.append(R[j]+e*q.info[0]*C[j]+(1 if q.kind=='large' else 12)*H-th*(L+u-1))
        assert (max(grad)-dot(q.w,grad))*(1+isqrt(s))<=1
        if s:E.append(sum((u-v)**2/(u+v+F(2,K)) for u,v in zip(q.w,w[-1])))
        w.append(q.w)
        assert q.W==sum(min(1,root(sum(E[i:r]),M)) for i,r in enumerate(ends))
        c['unrounded' if S is None else 'grid']+=1
        c['batch_updates']+=int(len(ev)>1)
def grid():
    for S in (2,4,16):
        for x,tau in product((F(i,17) for i in range(52)),repeat=2):
            a=F(int(S*x),S);lo=F(int(S*tau),S);hi=F(-((-S*tau)//1),S)
            f=max(0,a-lo)
            assert max(0,a-hi)<=max(0,x-tau)
            assert max(0,a-tau)<=f<=a
            assert abs(f-max(0,x-hi))<=F(1,S)
            assert mag(x,hi/2)-mag(a,tau/2)<=F(1,S)
            c['directed_rounding']+=1
            c['wrong_direction_undercharge']+=int(max(0,a-hi)<max(0,a-tau))
if __name__=='__main__':
    check7();check9();grid()
    for i in range(8):
        for h,e in [(F(0),F(1)),(F(1,3),F(1,2)),(F(9),F(2,3)),(F(45),F(1)),(F(2),F(0))]:
            for lib in (previous,policy):run(i,18,h,e,4+i%3,lib)
    print(c)
    (Path(sys.argv[1])/'math.json').write_text(json.dumps(c,sort_keys=True,indent=2)+'\n')
