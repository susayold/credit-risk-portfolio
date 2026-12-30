"""Independent exact tests of the local arguments. No earlier stage is imported."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys,json
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
n=Counter()
@lru_cache(None)
def roots(x,m=1<<40):
    y=x*m*m
    a=isqrt(y.numerator//y.denominator)
    return Q(a,m),Q(a+(a*a!=y),m)
def schedules(T):
    # 0 <= i < r_i <= T, T is the fictitious terminal disclosure
    return product(*(range(i+1,T+1) for i in range(T)))
def deriv(d,a):
    return (1 if d>=0 else -1)*(1-a*a/(abs(d)+a)**2)
@lru_cache(None)
def energy(w,v):
    return (v-w)**2*(1/(v+w+1)+1/(3-v-w))
@lru_cache(None)
def lower(x,w,v,arg):
    # The derivative magnitude decreases in the positive smoothing scale.
    low,high=roots(arg)
    total=0
    for a,b,c in ((x,w,v),(1-x,1-w,1-v)):
        total+=min(deriv(b-a,t*(a+Q(1,2)))*(c-b) for t in (low,high))
    return total
def motion():
    T=6
    for w in product([Q(0),Q(1,2),Q(1)],repeat=T+1):
        n['binary_simplex_paths']+=1
        e=[energy(a,b) for a,b in zip(w,w[1:])]
        for i in range(T):
            g=Q(0);q=Q(0)
            for s in range(i,T):
                prev=q-(e[s-1] if s>i else 0)
                if prev<1:
                    g+=lower(w[i],w[s],w[s+1],Q(1,i+1)+prev)
                if q>=1 and prev<1:n['delayed_disable']+=1
                q+=e[s]
                distance=2*abs(w[i]-w[s+1])
                if q>=1:
                    n['saturated']+=1
                    assert distance<=g+20
                else:
                    n['unsaturated']+=1
                    assert distance<=g+16*roots(q)[0]+2*roots(Q(1,i+1))[0]
                n['intervals']+=1
def scalar(y,r,onesided):
    T=len(r);m=3
    M=1<<(512*2*(T+1)**3).bit_length()
    p=[];u=Q(0);peak=0;release=[];book=[];signed=Q();D=Q()
    energies=[];slopes=[];scales=[]
    for s in range(T):
        mass=[sum(energies[i:min(len(energies),r[i])],Q()) for i in range(s)]
        W=sum(min(1,roots(q,M)[1]) for q in mass)
        theta=roots(Q(s+1),M)[1]+W
        peak=max(peak,sum(i<=s<end for i,end in enumerate(r)))
        D=theta+m*peak+2
        z=sum((Q(y[i]) for i in range(s) if r[i]==s),Q())
        raw=u+z
        u=min(D,raw) if onesided else min(D,max(-D,raw))
        active=[(p[i],roots(Q(1,i+1)+q,M)[1]) for i,q in enumerate(mass) if r[i]>s and q<1]
        def H(b):return sum((deriv(b-a,t) for a,t in active),Q())
        def F(b):return u+m*H(b)-theta*b
        l,h=Q(),Q(1)
        tau=Q(1,isqrt(s)+1)
        if F(l)<=0:b=l
        elif F(h)>=0:b=h
        else:
            for _ in range(128):
                b=(l+h)/2;v=F(b)
                if abs(v)<=tau:break
                if v<0:h=b
                else:l=b
            else:raise AssertionError('bisection')
        assert max(F(b)*(j-b) for j in (0,1))<=tau
        if u<raw:
            assert b==1
            n['upper_discards']+=1
        if u>raw:
            assert b==0 and not onesided
            n['lower_discards']+=1
        if p:energies.append((b-p[-1])**2)
        if not onesided and b>0 and sum(y[:s]) < -2*m*peak:
            n['symmetric_variant_violations']+=1
            if not (out/'control.json').exists():
                (out/'control.json').write_text(json.dumps(dict(y=y,releases=r,issue=s,raw_sum=sum(y[:s]),lower_target=-2*m*peak,
                  price=str(b),state=str(u),indexing='zero-based'),indent=2)+'\n')
        if onesided and b>0:
            assert sum(y[:s])>=-2*m*peak
            n['one_sided_positive']+=1
        p.append(b);slopes.append(H(b));book.append(u);release.append(z);scales.append(theta)
        signed+=b*z
    p.append(p[-1]);energies.append(Q())
    drift=sum(abs(p[i]-p[r[i]]) for i in range(T))
    move=sum(slopes[i]*(p[i+1]-p[i]) for i in range(T))
    W=sum(min(1,roots(sum(energies[i:r[i]],Q()))[0]) for i in range(T))
    assert drift<=move+10*W+2*roots(Q(T))[0]+Q(T,M)
    motion_cost=sum(book[i]*(p[i+1]-p[i]) for i in range(T))
    assert motion_cost+m*move<=scales[-1]/2+sum(Q(1,isqrt(i)+1) for i in range(T))-sum(a*b/2 for a,b in zip(scales,energies))
    for v in range(T+1):
        left=sum(y[:v])-sum(a*b for a,b in zip(y,p))
        rel=sum(release[:v])-signed
        assert left<=rel+m*(2*peak+drift)
        assert rel<=2*D+motion_cost
        n['prefix_checks']+=1
    n['scalar_paths']+=1
def scalar_tests():
    for r in schedules(4):
        for y in product((-3,0,3),repeat=4):
            for side in (False,True):scalar(y,r,side)
    for m in (1,3,8):
        r=tuple(min(40,i+m) for i in range(40))
        for y in [[3]*40,[-3]*40,[-3]*24+[3]*16,[3]*24+[-3]*16]:
            for side in (False,True):scalar(y,r,side)
    assert n["symmetric_variant_violations"]>0
def ledger():
    # Check lower-bound clipping and overflow in the actual two-half game.
    # h large enough for A<=h-max planned saving in the clipping argument.
    T=8;eta=Q(1,8);h=Q(32)
    for wait in (1,2,3,4):
        A=6*wait+2
        for bits in product((0,1),repeat=T):
            for shift in (0,eta):
                u=[1-shift]*4+[1+shift]*4
                a=[];true=Q();Z=Q();s=Q()
                for i,X in enumerate(bits):
                    reserve=Q()
                    for j,x in enumerate(a):
                        reserve=min(h,reserve+1-x*(bits[j] if j+wait<=i else 1))
                    target=u[i]*(2+2*eta+(eta/4 if i>=4 else 0))
                    x=min(target,1+reserve);a.append(x)
                    R=X*(target-x);noise=u[i]-X*target
                    true=min(h,true+1-X*x);s+=1-u[i]
                    if R:
                        assert true<=3*wait
                        n['strict_clips']+=1
                    assert A<=h-s
                    assert (true-s-A)**2<=(Z+noise-A)**2-A*R
                    Z=true-s
                    n['clipping_steps']+=1
    for cap,raw,ref in product(range(9),range(14),range(7)):
        if raw<cap:continue
        if ref<=cap:
            assert (cap-ref)**2<=(raw-ref)**2
            n['overflow_controls']+=1
def restart():
    # Enclose Gamma by a feasible lower value and a smoothed concave
    # tangent upper value. Test certificate >= upper and <= 3*lower.
    for T in range(2,7):
        for r in schedules(T):
            for k in range(1,min(4,T)):
                D=1<<(512*k*T*T).bit_length()
                def evaluate(p,M):
                    score=Q();grad=[Q()]*T
                    for i,j in enumerate(r):
                        u=k*sum(p[i:j])+Q(1,16*T)
                        score+=roots(u/(1+u),M)[1]
                        v=Q(k,2)*roots(1/(u*(1+u)**3),M)[1]
                        for t in range(i,j):grad[t]+=v
                    return score,grad
                p=[Q(1,T)]*T
                for _ in range(200):
                    f,g=evaluate(p,D)
                    j=g.index(max(g))
                    v=[int(i==j)-w for i,w in enumerate(p)]
                    d=sum(a*b for a,b in zip(g,v))
                    if d<=Q(isqrt(T-1)+1,4):break
                    step=Q(1)
                    while True:
                        q=[a+step*b for a,b in zip(p,v)]
                        f2,g2=evaluate(q,D)
                        if sum(a*b for a,b in zip(g2,v))>=d/2:break
                        step/=2
                        assert step>Q(1,2**100)
                    assert f2-f-Q(T,D)>=step*d/3
                    n['accepted_steps']+=1;p=q
                else:raise AssertionError('loop')
                val=min(Q(T),Q(3,2)*(f+d+Q(1,64)))
                aa,gg=evaluate(p,1<<48)
                tangent=aa+max(gg)-sum(a*b for a,b in zip(gg,p))+Q(k*T,1<<48)
                hi=min(Q(T),roots(Q(2),1<<48)[1]*tangent)
                lo=sum(min(1,roots(k*sum(p[i:j]))[0]) for i,j in enumerate(r))
                assert hi<=val<=3*lo
                n['certificates']+=1
def feasible_control():
    # Cash rule as in Lemma 11. Next-round release, always z=0, m=3.
    # Until the first positive price every transition has energy zero.
    import csv
    pairs=[]
    for a in (5,6,7,8,9,10,16,31,64,127):
        B=(a+5)//2+1
        T=a*a+B
        M=1<<(512*2*(T+1)**3).bit_length()
        for one in (False,True):
            state=y=total=fees=Q()
            for i in range(1,T+1):
                theta=roots(Q(i),M)[1]
                cap=theta+5
                state=min(cap,state+y)
                if not one:state=max(-cap,state)
                if i==a*a:assert state==(-(a+5) if not one else 3-a*a)
                # No open interval at a next-round decision, so the gradient is state-theta*p.
                if state<=0:p=Q()
                else:
                    assert i==T and state<theta
                    lo,hi=Q(),Q(1)
                    for _ in range(200):
                        p=(lo+hi)/2
                        if abs(state-theta*p)<=Q(1,isqrt(i-1)+1):break
                        if state>theta*p:lo=p
                        else:hi=p
                    else:raise AssertionError
                cash=i-fees;P=int(cash>=3)
                assert P==int(i>=3)
                if i==T:
                    assert total==3-a*a+2*B < -6 and fees==3*B
                    assert (p>0)==(not one)
                    assert state==(total if one else 2*B-a-5)
                    pairs.append([a,B,i,'upper_only' if one else 'symmetric',total,state,p,cash])
                else:assert p==0
                v=3 if a*a<=i<T else 0
                act=P*max(0,v-4*p)
                fees+=act
                assert fees<=i
                y=P*(act-1)
                total+=y
            n['cash_feasible_controls']+=1
    with (out/'cash_control.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['a','spend_rounds','test_issue','projection','prior_input_sum','state','price','free_cash']);w.writerows(pairs)
motion();scalar_tests();ledger();restart();feasible_control()
(out/'checks.json').write_text(json.dumps(dict(n),indent=2,sort_keys=True)+'\n')
print(n)
