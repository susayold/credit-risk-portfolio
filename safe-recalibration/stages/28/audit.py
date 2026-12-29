"""Check an ungrouped exact reconstruction, threshold ties and parent lemmas."""
from exact import Q,Rational,Queue,Scan,project,width
from panel import Anchored
from event27 import Event
from itertools import product
from collections import Counter
from math import isqrt,exp
from pathlib import Path
import sys,random,json
out=Path(sys.argv[1]);stats=Counter()
def ceil(x):return -(-x.numerator//x.denominator)
def root(x):
    n=0
    while n*n<x:n+=1
    return n
def power(x):
    a=Q(2)
    while a*a<x:a*=2
    while (a/2)**2>=x:a/=2
    return a
def quant(x,s):
    d=1
    while d<=(s+1)**6:d*=2
    return Q(ceil(x*d),d)
def psi(x,k):
    # integral of the piecewise affine slope
    u=1+k*x;v=Q();j=0
    while u>=1:
        w=min(u,2)-1
        v+=(1<<j)*(w*j+w*w/2)
        if u<=2:break
        j+=1;u/=2
    return v/k
def deriv(x,k):
    u=1+k*x;a=0
    while u>=2:u/=2;a+=1
    return u-1+a
def test_step(K,b,M):
    v=project(b,K,M)
    assert sum(v)==1 and min(v)>=0
    assert all((x*M).denominator==1 for x in v)
    assert max(u-deriv(x,K) for x,u in zip(v,b))-min(u-deriv(x,K) for x,u in zip(v,b) if x)<=Q(2*K,M)
    # Independent rational bisection for the mass multiplier.
    def raw(t):
        if t<=0:return Q()
        if t>=K+2:return Q(2)
        j=int(t);return Q((1<<j)*(t-j+1)-1,K)
    l=max(b)-(K+2);r=max(b)
    for _ in range(55):
        mid=(l+r)/2
        if sum(raw(u-mid) for u in b)>1:l=mid
        else:r=mid
    z=[raw(u-r) for u in b]
    assert max(abs(i-j) for i,j in zip(z,v))<=Q(1,M)+Q(1,10**10)
    stats['knot_tests']+=1

rng=random.Random(281)
for K in (2,3,4,7,8,15,17):
    for _ in range(50):
        b=[Q(rng.randrange(-20,20),rng.randrange(1,9)) for j in range(K)]
        test_step(K,b,1<<18)
    for b in ([Q(0)]*K,[Q(10000)]+[Q(0)]*(K-1),[Q(j%4) for j in range(K)]):test_step(K,b,1<<18)
for i in range(1,70):
    for j in range(21):
        a=Q(1,4**j)
        for x in (a,a+Q(1,1<<80),a-Q(1,1<<80),Q(1,i)):
            assert width(x)==power(x)
            stats['width_checks']+=1
for kind in (0,1,2):
    fast,slow=Queue(),Scan();pending=[]
    for t in range(1,451):
        done=[]
        if pending and t%4==0:done=[pending.pop(rng.randrange(len(pending)))]
        for q in (fast,slow):
            for i in done:q.exclude(i)
        W,terms=fast.read();ref,flat=slow.read()
        assert W==ref and Counter({(x,b):n for x,b,n in terms})==Counter((x,b) for x,b,_ in flat)
        step=(Q(),Q(1,64) if t%3==0 else Q(),Q(rng.choice([0,0,1,2,3]),256))[kind]
        for q in (fast,slow):
            q.move(step,done);q.add(t,Q(t%5,4))
        pending.append(t);stats['pool_ties']+=1
# Hinge potential including the scale switch and record update.
def phi(x,b):
    if x>=0:return x
    if x<=-b:return -b/2
    return x+x*x/(2*b)
for b in (Q(1,7),Q(1),Q(13)):
    for x,y in product([Q(i,4) for i in range(-20,21)],repeat=2):
        assert phi(x,b+1)<=phi(x,b)
        assert 0<=phi(y,b)-phi(x,b)-min(1,max(0,1+x/b))*(y-x)<=(y-x)**2/(2*b)
        stats['potential_pairs']+=1

def check(X,Z,end,h,m):
    K=len(X[0]);T=len(X);k=K.bit_length()-1
    a=Rational(K,h,m,True,True);b=Rational(K,h,m,False,True)
    acts=[];events=[]
    for t,x in enumerate(X):
        arr=[(i,Z[i]) for i in range(t) if end[i]==t];events+=arr+[(t,None)]
        u=a.update(x,arr[::-1]);v=b.update(x,arr)
        assert u==v and a.p==b.p and a.dual==b.dual and a.cash==b.cash
        acts.append(u)
        assert a.cash==sum(max(0,abs(y-Z[i])-abs(Z[i])) if end[i]<=t else y for i,y in enumerate(acts))<=t+1
    for i in range(T):
        if end[i]==T:
            events.append((i,Z[i]))
            for p in (a,b):p.event(i,Z[i]);p.open.pop(i)
    assert a.trace==b.trace
    starts={i:t for t,(i,z) in enumerate(events,1) if z is None}
    ends={i:t for t,(i,z) in enumerate(events,1) if z is not None}
    R=[Q()]*K;rows=[];Y=J=Q();ener=[];wt=[]
    for idx,((i,z),(s,w,W,theta,g,gap,C,y,jr)) in enumerate(zip(events,a.trace)):
        assert idx+1==s and (y,jr)==(Y,J)
        last=max(j for j in starts if starts[j]<=s)
        for j in starts:
            if starts[j]<=s<=ends[j]:assert j<=last<end[j]
            if j<=last<end[j]:assert starts[j]<=starts[last]<=ends[j]
        H=[Q()]*K;U=Q()
        for j,lo in starts.items():
            if lo>=s:continue
            q=sum(ener[lo-1:min(s-2,ends[j])],Q())
            alpha=power(q+Q(1,lo));U+=min(1,alpha)
            if q<1 and s<=ends[j]:
                for t,v in enumerate(wt[lo-1]):
                    d=w[t]-v;c=alpha*(v+Q(1,K))
                    H[t]+=d*(2*c+abs(d))/(abs(d)+c)**2
        assert W==U and theta==root(Q(s,k))+W/k+(m-2)*min(h,s)/root(k)
        B=min(h,s)*root(k)
        p=min(1,max(0,1+(Y-J+sum(v*r for v,r in zip(w,C)))/B))
        expected=tuple(r+(m-2)*p*c+6*h1-theta*deriv(v,K) for r,h1,v,c in zip(R,H,w,C))
        assert g==expected and gap==max(g)-sum(x*y for x,y in zip(w,g))<=Q(1,root(s))
        if wt:
            e=sum((x-y)**2/(x+y+Q(2,K)) for x,y in zip(w,wt[-1]))
            ener.append(quant(e,s-1))
            assert sum(psi(v,K)-psi(u,K)-deriv(u,K)*(v-u) for u,v in zip(wt[-1],w))>=e/2
        wt.append(w)
        if z is None:rows.append(X[i])
        else:
            gain=[abs(z)-abs(z-x) for x in X[i]]
            rows[i]=[max(0,-v) for v in gain];R=[x+y for x,y in zip(R,gain)]
        c=[Q()]*K
        for x in rows:c=[min(h,v+1-u) for v,u in zip(c,x)]
        assert min(c)>=0 and tuple(c)==(a.trace[s][6] if s<len(events) else a.C)
        Y+=sum(x*(y-z) for x,y,z in zip(w,C,c));J=max(J,Y)
        stats['exact_events']+=1
    stats['exact_paths']+=1
    return acts

for e in product(*(range(i+1,5) for i in range(4))):
    for Z in product((Q(0),Q(3)),repeat=4):
        check([[0,1],[2,1],[1,0],[0,2]],Z,e,Q(2),Q(3))
for h in (Q(1,2**120),Q(1),Q(2**128),Q(7,3)):
    for m in (Q(2),Q(16,7),Q(3)):
        for K in (2,3,7):
            X=[[Q(rng.randrange(8),7) for _ in range(K)] for i in range(8)]
            z=[Q(-2**105),Q(2**123)]+[Q(rng.randrange(-4,8),5) for _ in range(6)]
            check(X,z,[4,2,6,8,7,8,8,8],h,m)
X=[[Q(0),Q(1)],[Q(2),Q(1)]]*5
x=check(X,[0]*10,[10]*10,Q(3),Q(3))
assert x[:5]==check(X[:5],[3]*5,[5]*5,Q(3),Q(3))

# Direct event feed exercises alternative tie orders in the parent controller.
for L in (2,3,5,8):
    T=4*L*L;warm=2*L;P=2*L-1;delta=1/(1+exp(-1/64))-.5
    for h in (Q(1,4),Q(1),Q(warm)):
        for order in ('increasing','reverse','random'):
            a=Event(2,h,3,T,True);reg=0.;cash=Q()
            for t in range(warm):
                a.update([0,0],[] if t==0 else [(t-1,0)])
            a.event(warm-1,Q())
            # Issue proposals passed by the real cash filter in a second ledger.
            from controllers import Cash,grid
            guard=Cash(3)
            for t in range(warm):guard.play(t+1,Q(),[] if t==0 else [(t-1,0)])
            arr=[(warm-1,0)]
            for block in range(2*P):
                z=Q(1-block%2);idx=[]
                for t in range(L):
                    i=len(a.X);idx.append(i);a.X.append([Q(0),Q(1)])
                    w=a.event(i);v=grid(w)[1];y=guard.play(i+1,v,arr);arr=[]
                    assert y==v and guard.p==0
                    reg+=float(abs(z-y)-abs(z))
                if order=='reverse':idx.reverse()
                if order=='random':rng.shuffle(idx)
                for i in idx:a.event(i,z)
                arr=[(i,z) for i in idx]
            assert abs(reg-P*L*delta)<1e-8 and abs(a.drift-2*P*(L-1)*delta)<1e-8
            stats['batch_paths']+=1
print(stats)
(out/'audit.json').write_text(json.dumps(stats,sort_keys=True,indent=2)+'\n')
