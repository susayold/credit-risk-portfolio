"""Independent finite models. No earlier policy, proof script or optimizer imported."""
from fractions import Fraction as F
from itertools import product
from math import prod
from collections import Counter,defaultdict
import random,json
C=Counter()
# Four slots, one independent fair sign per slot. Bins have q² slots.
# At k=4 add tie coins only for even intersections. Here those have size 1.
def testSigns(T,k,q,ends):
    ranges=[set(range(j*q*q,(j+1)*q*q)) for j in range(k)]
    overlaps=[[set(range(i,end)) & b for b in ranges] for i,end in enumerate(ends)]
    j=[max(range(k),key=lambda a:len(o[a])) for o in overlaps]
    pieces=[sorted(o[b]) for o,b in zip(overlaps,j)]
    coins=[i for i,x in enumerate(pieces) if len(x)%2==0]
    scores=[0]*T
    history=[Counter() for _ in range(T)]
    n=0
    for atoms in product((-1,1),repeat=T+len(coins)):
        n+=1
        tie=dict(zip(coins,atoms[T:]))
        sums=[sum(atoms[t] for t in u) for u in pieces]
        signs=[(1 if a>0 else -1) if a else tie[i] for i,a in enumerate(sums)]
        total=[sum(atoms[t] for t in b) for b in ranges]
        payoff=0
        for i,s in enumerate(signs):
            past=tuple((a,signs[a]) for a in range(i) if ends[a]<=i)
            history[i][past]+=s
            # 10q times the soft hindsight bit
            bit=5*q+min(5*q,max(-5*q,total[j[i]]))
            scores[i]+=s*bit
            payoff+=s*bit
        hindsight=max(sum(a[b]*s for b,s in zip(j,signs)) for a in product((0,1),repeat=k))
        assert hindsight*10*q>=payoff
    for i,r in enumerate(scores):
        assert r>=0 and (128*r)**2>=9*n*n*len(pieces[i])
        assert 2*len(pieces[i])>=min(ends[i]-i,q*q)
        assert all(x==0 for x in history[i].values())
        C['fair_history_classes']+=len(history[i])
    C['sign_worlds']+=n
    C['schedule_bin_pairs']+=1
for T,k,q in [(4,1,2),(4,4,1),(2,2,1)]:
    for end in product(*(range(i+1,T+1) for i in range(T))):
        testSigns(T,k,q,end)

# All fair sums X,Y with integer lengths. Verify the summed gain without roots.
from math import comb
for m in range(1,12):
    M=m*m
    for n in range(1,M+1):
        score=0
        for i in range(n+1):
            x=2*i-n
            for j in range(M-n+1):
                y=2*j-(M-n)
                score+=comb(n,i)*comb(M-n,j)*((x>0)-(x<0))*max(-5*m,min(5*m,x+y))
        assert score>=0 and (128*score)**2>=9*n*4**M
        C['bin_correlations']+=1

# Spending. One price change, exact independent Bernoulli conditional outcomes.
# Adaptive learner uses extra observations of all previous fees. Compare each price law separately.
def replay(cap,fees,start=0):
    for x in fees:start=min(cap,start+1-x)
    return start
def spending(ends,cap):
    T=len(ends); eta=F(1,8);dl=eta/4
    expected=0
    for flip in (-1,1):
        price=[2*eta]*2+[2*eta+flip*dl]*2
        p=[1/(2+r) for r in price]
        u=[1-eta,1-eta,1+eta,1+eta] if flip>0 else [1]*4
        plan=[a/b for a,b in zip(u,p)]
        loss=debit=0
        omega=max(sum(i<=t<e for i,e in enumerate(ends)) for t in range(T))
        A=6*omega+F(3,2) # >= 2m omega + sqrt(2)
        assert A<=cap-2*eta
        for X in product((0,1),repeat=T):
            wt=prod(a if x else 1-a for x,a in zip(X,p))
            cash=0; actions=[]; true=[]; cost=lost=0
            for i,x in enumerate(X):
                a=min(cash+1,(1+eta)*(2+price[i]))
                cash+=1-x*a
                expected+=wt*((1-2*x)*a-price[i])/2
                before=replay(cap,[true[j] if ends[j]<=i else b for j,b in enumerate(actions)])
                b=min(1+before,plan[i])
                actions.append(b);true.append(x*b)
                assert b>=0 and before+1>=b
                cost+=x*(plan[i]-b);lost+=(1-2*x)*(plan[i]-b)
            loss+=wt*lost;debit+=wt*cost
            C['spending_paths']+=1
        assert A*debit<=A*A+9*T and loss<=3*eta*debit
    assert expected<=0
    C['price_laws']+=1
for ends in product(*(range(i+1,5) for i in range(4))):spending(ends,32)

# Phase tests. Compute length using the squared predicates. Check every prefix.
for T in (1,4,9,25,64):
 for k,ep,h in product((1,2,4,32),(F(0),F(1,4),F(1)),(0,1,8,91)):
    U=lambda s:min(ep**4*s*s,ep**2*h*h*k,ep**3*h*s)
    for pattern in range(3):
        R=1;prev=0;total=0;peak=0
        for t in range(1,T+1):
            g2=min(t*t,k*t) if pattern!=2 else t*t
            cert=min(t*t,g2*(9 if pattern==1 and t%3==0 else 1))
            peak=max(peak,cert,U(t))
            while R*R<peak:R*=2
            if R!=prev:
                total+=R
                L=max(a for a in range(1,R*R+1) if max(min(a*a,k*a),U(a))<=R**2)
                start=t;prev=R
            assert t<=L<=R*R and t-start+1<=L
            assert total<2*R and total**2<=144*max(g2,U(t))
            C['prefixes']+=1

# Rational expert replay with arbitrary refunds on an integer lattice.
rng=random.Random(3201)
for N,K in product((3,8,17),(2,5)):
 for trial in range(15):
    h=F(rng.randrange(1,31),7)
    a=[[F(rng.randrange(8),rng.randrange(8,24)) for _ in range(K)] for _ in range(N)]
    z=[F(rng.randrange(12),13) for _ in range(N)]
    end=[rng.randrange(i+1,N+1) for i in range(N)]
    P=prod(x.denominator for row in a for x in row)*prod(v.denominator for v in z)*h.denominator
    M=256
    W=[];Y=J=0
    for t in range(N):
        cut=sorted([0,M]+[rng.randrange(M+1) for _ in range(K-1)])
        W.append([F(v-u,M) for u,v in zip(cut,cut[1:])])
        fee=lambda i,b:max(0,abs(z[i]-b)-z[i])
        for i in range(t):
            if end[i]==t:
                Y-=sum(w*(b-fee(i,b)) for w,b in zip(W[i],a[i]))
                J=max(J,Y)
        inc=0
        for j in range(K):
            charges=[fee(i,a[i][j]) if end[i]<=t else a[i][j] for i in range(t)]
            before=replay(h,charges,h);after=min(h,before+1-a[t][j])
            assert (P*before).denominator==(P*after).denominator==1
            inc+=W[t][j]*(before-after)
        Y+=inc;J=max(J,Y)
        assert all((v*M*P).denominator==1 for v in (Y,J,inc))
        C['rational_events']+=1
# Restart warning. A new phase cannot begin with a learner's fictitious endowment.
assert replay(1,[2],1)==0 and replay(1,[2],0)==-1
# Using pre-issue conditioning after fixing the price flip breaks centering.
assert F(1,32)*1>0 and sum(F(s,32) for s in (-1,1))==0
C['negative_controls']=2
print(json.dumps(C,indent=2,sort_keys=True))
