"""Independent Decimal audit of the real inequalities, GD21 Lemmas 7 and 9."""
from decimal import Decimal as D, getcontext
from itertools import product
from collections import Counter
from pathlib import Path
from random import Random
import sys,json
getcontext().prec=60
zero,one=D(0),D(1)
tol=D('1e-42')
stats=Counter()
rng=Random(2207)
def check(tag,lhs,rhs):
    assert lhs<=rhs+tol,(tag,lhs,rhs)
    stats[tag]+=1

def energy(u,v):
    return sum((x-y)**2/(x+y+2*one/len(u)) for x,y in zip(u,v))
def motion(path,end):
    # Every interval starting at i ends before end[i], including terminal n.
    n=len(end);k=len(path[0]);ee=[energy(x,y) for x,y in zip(path,path[1:])]
    lin=W=dist=zero
    for i,r in enumerate(end):
        left=path[i];q=zero;grad=zero;rem=zero
        for s in range(i,r):
            lag=sum(ee[i:max(i,s-1)],zero)
            if lag<1:
                alpha=(one/(1+i)+lag).sqrt()
                cur=err=zero
                for a,b,c in zip(left,path[s],path[s+1]):
                    width=alpha*(a+one/k); u=abs(b-a);v=abs(c-a)
                    slope=(1-(width/(u+width))**2)*(1 if b>=a else -1)
                    step=slope*(c-b)
                    delta=v*v/(width+v)-u*u/(width+u)-step
                    check('coordinate',delta,4*(c-b)**2/(min(1,alpha)*(b+c+2*one/k)))
                    check('convexity',0,delta)
                    cur+=step;err+=delta
                check('taylor',err,min(4*ee[s].sqrt(),4*ee[s]/min(1,alpha)))
                if q+ee[s]<1:
                    rem+=err
                    check('parity',rem,14*(q+ee[s]).sqrt())
                grad+=cur
            q+=ee[s]
        d=sum(abs(a-b) for a,b in zip(left,path[r]))
        if q>=1:check('saturated',d,grad+20)
        else:check('unsaturated',d,grad+16*q.sqrt()+2/(one+i).sqrt())
        dist+=d;lin+=grad;W+=min(1,q.sqrt())
    check('lemma7',dist,lin+20*W+4*D(n).sqrt())

def scalar(y,r,upper):
    # Compute inputs from scratch. n stands for censoring, not last play.
    m=D(3);n=len(y);state=W=peak=lin=zero;scale=[];pred=[];H=[];ee=[];caps=[]
    def w(j):
        return sum((min(one,sum(ee[i:min(r[i],j)],zero).sqrt()) for i in range(j)),zero)
    arrivals=[sum((y[i] for i in range(t) if r[i]==t),zero) for t in range(n)]
    for t in range(n):
        live=[i for i in range(t) if r[i]>t]
        peak=max(peak,len(live)+1)
        theta=D(t+1).sqrt()+w(max(0,t-1))
        bound=theta+3*peak+2;raw=state+arrivals[t]
        state=min(raw,bound) if upper else min(bound,max(-bound,raw))
        anchors=[]
        for i in live:
            q=sum(ee[i:t-1],zero)
            if q<1:anchors.append((pred[i],one/(i+1)+q))
        def grad(p):
            return sum(((p-a)/((p-a)**2+width).sqrt() for a,width in anchors),zero)
        def coef(p):return state+m*grad(p)-theta*p
        lo=zero;hi=one
        if coef(lo)<=0:p=lo
        elif coef(hi)>=0:p=hi
        else:
            for _ in range(120):
                p=(lo+hi)/2
                if abs(coef(p))<=one/D(t+1).sqrt():break
                if coef(p)>0:lo=p
                else:hi=p
        check('scalar_gap',max(-p*coef(p),(1-p)*coef(p)),one/D(t+1).sqrt())
        if raw!=state:
            assert p==int(raw>state)
            stats['positive_discard' if raw>state else 'negative_discard']+=1
        if upper and p>0:check('upper_only',-2*m*peak,sum(y[:t],zero))
        if t:ee.append((p-pred[-1])**2)
        scale.append(theta);pred.append(p);H.append(grad(p));caps.append(state)
    pred.append(pred[-1]);ee.append(zero)
    delta=[pred[i+1]-pred[i] for i in range(n)]
    travel=sum(abs(pred[r[i]]-pred[i]) for i in range(n))
    hdot=sum(a*b for a,b in zip(H,delta));udot=sum(a*b for a,b in zip(caps,delta))
    W=w(n)
    check('scalar_motion',travel,hdot+10*W+2*D(n).sqrt())
    check('scalar_telescope',udot+m*hdot,scale[-1]/2+2*D(n).sqrt()-sum(a*b for a,b in zip(scale,ee))/2)
    pay=sum(x*p for x,p in zip(y,pred));obs=sum(x*p for x,p in zip(arrivals,pred))
    for v in range(n+1):
        raw=sum(y[:v],zero)-pay;reordered=sum(arrivals[:v],zero)-obs
        check('abel_prefix',reordered,2*bound+udot)
        check('reorder',raw,reordered+2*m*peak+m*travel)
        check('lemma9_pre_absorb',raw,2*bound+2*m*peak+scale[-1]/2+(2*m+2)*D(n).sqrt()+10*m*W-sum(a*b for a,b in zip(scale,ee))/2)
    stats['scalar_runs']+=1
    return pred[-1]

def schedule(n,j):
    if j==0:return [n]*n
    if j==1:return list(range(1,n+1))
    if j==2:return [min(n,(i//6+1)*6) for i in range(n)]
    return [rng.randint(i+1,n) for i in range(n)]
for k in (2,3,5,8):
    for j in range(48):
        n=(5,9,17,33)[j//12];path=[]
        for t in range(n+1):
            if j%3==0 or t==n:u=[int(i==t%k) for i in range(k)]
            elif j%3==1:u=[rng.choice((0,1,10**12,rng.randrange(100))) for _ in range(k)]
            else:u=[1+(i==0)*t for i in range(k)]
            u[-1]+=int(not sum(u));path.append([D(x)/sum(u) for x in u])
        motion(path,schedule(n,j%4))
for n in range(1,5):
    for r in product(*(range(i+1,n+1) for i in range(n))):
        for y in product((D(-3),D(3)),repeat=n):
            for upper in (False,True):scalar(y,r,upper)
for j in range(32):
    n=32
    y=[D(rng.choice([-3,-1,0,1,3])) for _ in range(n)]
    for upper in (False,True):scalar(y,schedule(n,j%4),upper)
for sign in (-1,1):
    for upper in (False,True):scalar([D(sign*3)]*48,schedule(48,1),upper)
y=[D(-1)]*300+[D(2)]*12+[zero]
assert scalar(y,schedule(313,1),False)>0 and scalar(y,schedule(313,1),True)==0
# n frozen anchors then n linear moves between two vertices, all hidden.
# Each increment has energy at most 2/n^2, and each anchor travels two.
n=10000
bound=40*n*(D(2)/n).sqrt()+4*D(2*n).sqrt()
assert 2*n>bound
report=dict(counts=dict(stats),omitted_gradient=dict(distance_lower=2*n,rhs_upper=int(bound)+1),
            precision=getcontext().prec,tolerance=str(tol))
print(stats)
(Path(sys.argv[1])/'movement.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
