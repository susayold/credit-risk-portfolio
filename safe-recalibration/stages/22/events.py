"""Event-level adversarial oracle. Rebuilds cash from zero on each replay.
Uses the policies solely to generate paths, also tests arbitrary weights."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from decimal import Decimal as D, getcontext
from math import isqrt
from random import Random
import json,sys,importlib.util
import policy
getcontext().prec=70
sp=importlib.util.spec_from_file_location('legacy',Path('../19/fast.py'))
legacy=importlib.util.module_from_spec(sp);sp.loader.exec_module(legacy)
stats=Counter()
def dec(x):return D(x.numerator)/D(x.denominator)
def inner(w,v):return sum(a*b for a,b in zip(w,v))
def norm(a,b):return sum(abs(u-v) for u,v in zip(a,b))
def sub(a,b):return tuple(u-v for u,v in zip(a,b))
def gain(x,z):return abs(z)-abs(z-x)
def fee(x,z):return max(F(0),-gain(x,z))
def replay(h,k,charges):
    C=[h]*k
    for row in charges:
        C=[min(h,a+1-b) for a,b in zip(C,row)]
        assert min(C)>=0
    return C
def slope(x,B):return min(F(1),max(F(0),1+x/B))
def small(Y,J,z,B):
    x=Y-J+z;v=slope(x,B)
    return J+v*x-B*(1-v)**2/2
def mid(Y,J,z,B):
    u=B/(B+J-Y)
    return J+B*u+z*u*u,2*z*u**3/B,u*u
def old(Y,J,z,B):
    u=((dec(Y)-dec(J))/B).exp()
    return dec(J)+u*(B+dec(z)),u*dec(z)/B
def energy(a,b):return sum((u-v)**2/(u+v+F(2,len(a))) for u,v in zip(a,b))

def game(n,k,h,e,seed,mode):
    rng=Random(seed)
    r=[(i+1,n,min(n,6*(i//6+1)),rng.randint(i+1,n))[mode] for i in range(n)]
    # Each column feasible even from global zero, including every reservation.
    x=[];z=[]
    for t in range(n):
        bal=replay0(h,k,x,z,r,t)
        row=tuple(min(1+b,rng.choice((F(0),F(1),F(2),2+e,2+e,F(5,4)))) for b in bal)
        x.append(row);z.append(rng.choice((2+e,F(0),F(-2**90),F(1,3),F(2**85))))
    return x,z,r
def replay0(h,k,x,z,r,t):
    C=[F(0)]*k
    for i,row in enumerate(x[:t]):
        C=[min(h,c+1-(fee(v,z[i]) if r[i]<=t else v)) for c,v in zip(C,row)]
        assert min(C)>=0
    return C

def run(n,K,h,e,seed,mode):
    x,z,r=game(n,K,h,e,seed,mode)
    fixed=policy.BitPolicy(K,h,e,n);a=policy.BitAnytime(K,h,e);prior=legacy.BitPolicy(K,h,e,n)
    A=[[],[],[]];w=[];before=[];snaps=[]
    for t in range(n):
        arrivals=[(i,z[i]) for i in range(t-1,-1,-1) if r[i]==t]
        for j,pol in enumerate((fixed,a,prior)):
            y=pol.update(x[t],arrivals);A[j].append(y)
            total=sum(fee(v,z[i]) if r[i]<=t else v for i,v in enumerate(A[j]))
            assert 0<=y<=max(x[t]) and total<=t+1
            if j!=1:assert total==pol.cash
            assert y.denominator>0
            stats[('new_fixed','new_anytime','legacy_fixed')[j]]+=1
        w.append(fixed.w);before.append(prior.w)
        snaps.append((fixed.info,fixed.Y,fixed.J,fixed.C))
    stats['restart_phases']+=a.phases
    stats[fixed.kind+'_streams']+=1
    if fixed.kind=='large':
        assert A[0]==A[2]
        return
    if not h:
        assert all(max(u)<=1 for u in x)
        return
    if fixed.kind=='small':
        # Original lagged maximum calculation on actual old weights.
        cs=[];M=J=L=E=F(0);k=K.bit_length()-1
        B=dec(h)*D(k).sqrt()
        priorM=priorJ=F(0);lin=D(0)
        for t in range(n):
            c=replay(h,K,[tuple(fee(v,z[i]) for v in row) if r[i]<=t else row for i,row in enumerate(x[:t+1])])
            nxt=before[t+1] if t+1<n else (F(1),)+(F(0),)*(K-1)
            y=inner(sub(nxt,before[t]),c)
            lin+=max(D(0),1+dec(priorM-priorJ)/B)*dec(y)
            priorM,priorJ=M,J
            M+=y;J=max(J,M);E+=energy(before[t],nxt)
        assert dec(J)<=B/2+lin+3*dec(h*h*E)/(2*B)+D('1e-48')
        stats['legacy_small_bound']+=1
    for name,weights in [('new',w),('legacy',before),('vertices',[tuple(F(j==(s+seed)%K) for j in range(K)) for s in range(n)])]:
        audit(x,z,r,weights,h,e,fixed.B,fixed.kind,snaps if name=='new' else None)

def audit(x,z,r,w,h,e,B,kind,snaps):
    n=len(x);K=len(w[0]);m=2+e;midcase=(kind=='middle')
    bo=8*max(D(1),dec(e*h*n).sqrt())
    charged=[];C=[h]*K;Y=J=F(0);issued=[];Eprev=F(0)
    actual=initial=F(0)
    projected=excess=loss=linear=paircost=drift=F(0)
    energy_total=F(0)
    # The terminal vertex below may be arbitrary. Choose the first.
    for t in range(n):
        u=w[t]
        for i in [s for s in range(t) if r[s]==t]+[t]:
            issue=(i==t);pre=C;z0=inner(u,C)
            if issue:
                charged.append(x[i])
            else:
                charged[i]=tuple(fee(v,z[i]) for v in x[i])
            C=replay(h,K,charged);z1=inner(u,C)
            defect=F(0) if issue else m*norm(w[i],u)
            if not issue:
                d=inner(w[i],sub(charged[i],x[i]))
                stats['refunds']+=1
                if w[i]!=u and d!=inner(u,sub(charged[i],x[i])):stats['unequal_refund_weights']+=1
            else:
                d=inner(u,x[i])-1 if midcase else z0-z1
                assert d>=inner(u,x[i])-1
                stats['issues']+=1
            Y1=Y+d;J1=max(J,Y1)
            assert z1<=z0-d+defect and abs(d)<=3
            if midcase:
                f,alpha,l=mid(Y,J,z0,B)
                fo,ao=old(Y,J,z0,bo)
                assert mid(Y1,J1,z1,B)[0]<=f+alpha*d+defect
                assert old(Y1,J1,z1,bo)[0]<=fo+ao*dec(d)+dec(defect)+D('1e-48')
                stats['each_middle_potential']+=1
                if issue:
                    issued.append((alpha,ao))
                    q=inner(u,tuple(fee(v,z[t]) for v in x[t]))-1
                    g=inner(u,tuple(gain(v,z[t]) for v in x[t]))
                    v=inner(u,x[t])*(1-e*alpha/2)
                    assert g-gain(v,z[t])+e*alpha*q<=e*e*alpha/2
                    stats['cancellation']+=1
                else:
                    Q=t-i+sum(i<release<=t for release in r)
                    assert abs(alpha-issued[i][0])<=(h*2*norm(w[i],u)+9*min(h,Q))/B
                    assert abs(ao-issued[i][1])<=dec(h*norm(w[i],u)+6*min(h,Q))/bo+D('1e-48')
                    stats['each_price_pair']+=1
            else:
                assert small(Y1,J1,z1,B)<=small(Y,J,z0,B)+defect
                stats['small_potential']+=1
                if issue:
                    p=w[t-1] if t else snaps_initial(K,n)
                    l=slope(Y-J+inner(p,pre),B)
                    alpha=F(0)
            if not issue:
                drift+=defect
                if midcase:
                    paircost+=m*(2*h*norm(w[i],u)+9*min(h,Q))/B
            Y,J=Y1,J1
        if snaps:
            info,y1,j1,c1=snaps[t]
            assert info==(l,alpha,inner(u,x[t])) and (Y,J,tuple(C))==(y1,j1,c1)
            stats['implementation_states']+=1
        # True-fee and charged excess are separately dominated.
        assert sum(inner(w[i],q)-1 for i,q in enumerate(charged))<=Y<=J
        nxt=w[t+1] if t+1<n else (F(1),)+(F(0),)*(K-1)
        E=energy(u,nxt);change=inner(nxt,C)-z1
        if midcase:
            assert abs(mid(Y,J,z1,B)[2]-l)<=6/B
        else:
            lhs=small(Y,J,z1+change,B)-small(Y,J,z1,B)
            assert lhs<=l*change+h*h*(E+Eprev/2)/B
        actual+=inner(u,tuple(fee(v,z[t]) for v in x[t]))-1
        assert actual<=J
        weighted=inner(u,tuple(gain(v,z[t]) for v in x[t]))
        proposal=(1-e*alpha/2)*inner(u,x[t])
        excess+=fee(proposal,z[t])-1
        projected=max(projected,excess)
        assert projected<=J
        loss+=weighted-gain(proposal,z[t])
        linear+=l*change
        energy_total+=E
        if midcase:
            # Drift in lambda from issue to weight change, without Cauchy.
            initial+=6*abs(change)/B
        Eprev=E
        stats['weight_moves']+=1
    if midcase:
        censored=m*sum(t==n for t in r)
        rhs=e*(B+h+drift+paircost+censored+linear+initial)+e*e*h*n/B
    else:
        rhs=e*(h+B/2+drift+linear+3*h*h*energy_total/(2*B))
    assert loss+e*projected<=rhs
    stats['aggregate_joint_certificates']+=1

def snaps_initial(K,n):
    M=1<<(512*K*(n+1)**3).bit_length()
    return tuple(F(M//K+(i<M%K),M) for i in range(K))

def controls():
    # Prefix-feasible trace (0,2,0) can begin with 2 in observation order.
    assert max(0,0-1,2-2,2-3)==0 and 2>1
    # Net excess can erase an earlier record, even on the path (2,0).
    assert max(1,0)>sum(a-1 for a in (2,0))
    # Zero on the issue mixture, positive refund under the new weights.
    assert inner((1,0),(0,2))==0 and inner((0,1),(0,2))==2
    # Twelve pending 3s spend 24 stored credits, followed by a 1. All
    # thirteen release together and refund in index order. Before the
    # last refund a gap of length one has spanned 12 other refunds.
    h=F(24);B=F(336);K=4
    rows=[(F(3),)*K]*12+[(F(1),)*K]
    assert min(replay(h,K,rows))==0
    C=replay(h,K,[(F(0),)*K]*12+rows[-1:]);assert min(C)==h
    alpha=mid(F(-12),F(24),h,B)[1]
    assert alpha>9/B and alpha<=9*14/B
    return dict(alpha=str(alpha),delay_only_bound=str(9/B),event_bound=str(9*14/B))

for K in (4,5):
    for e in (F(1),F(1,2),F(1,8)):
        n=16
        for h in (F(0),e*n/4,e*n/2,3*e*n/4,e*n):
            for mode in range(4):
                run(n,K,h,e,2200+K+mode+int(e*16),mode)
run(16,3,F(4),F(0),2299,2)
report=dict(counts=dict(stats),batch_control=controls(),old_tolerance='1e-48',old_decimal_precision=70)
print(report)
(Path(sys.argv[1])/'events.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
