"""Deterministic attempts at falsification. No sampled bound is used as proof."""
import numpy as np
import pandas as pd
from math import sqrt
from anytime import Stream
from reference import Reference
import anytime
from itertools import product
import json,gzip
from fractions import Fraction as F

def counterexample():
    # Reachable with T=16, K=2, h=0, m=1, first issue unreleased.
    ref=Reference(2,1,0,16)
    x=np.array([0.,1.]);u=np.array([.5,.5])
    ref.prepare(x,[]);ref.commit(u)
    ref.prepare(x,[])
    points=[]
    for a in [0.,.49,.5,.51,1.]:
        w=np.array([a,1-a])
        points.append((a,ref.eval(w)[0],ref.gap(w)))
    assert points[2][2]==0 and all(p[1]>points[2][1] for j,p in enumerate(points) if j!=2)
    pd.DataFrame(points,columns=['first_weight','value','gap']).to_csv('results/stationary.csv',index=False)
    print(points)
def scalar():
    rng=np.random.default_rng(1313)
    rows=[]
    for K in [2,3,32,4096,1000000]:
        n=100000
        a,x,z=rng.random((3,n))**5
        alpha=np.exp(rng.uniform(-13,np.log(sqrt(2)),n))
        width=alpha*(a+1/K)
        def f(u):return (u-a)**2/(width+abs(u-a))
        grad=np.sign(x-a)*(1-(width/(width+abs(x-a)))**2)
        rest=f(z)-f(x)-grad*(z-x)
        e=(z-x)**2/(x+z+2/K)
        limit=10*e/np.minimum(1,alpha)
        assert np.all(rest<=limit+1e-12) and rest.min()>=-1e-12
        rows.append([K,n,(rest-limit).max(),(rest/(limit+1e-12)).max()])
    pd.DataFrame(rows,columns=['K','samples','max_excess','largest_fraction']).to_csv('results/taylor.csv',index=False)
def interval():
    # Exhaust all binary vertex paths of length 13, testing each first anchor.
    # Also random diffuse states to exercise the unsaturated case.
    rng=np.random.default_rng(13130)
    rows=[]
    for kind in ('vertices','diffuse','intermittent'):
        n=8192
        if kind=='vertices':
            a=np.array(list(product((0.,1.),repeat=13)))
            w=np.stack([a,1-a],axis=-1)
        else:
            w=rng.dirichlet(np.ones(5)*30,(n,13))
            if kind=='intermittent':w[:,6]=np.eye(5)[rng.integers(0,5,n)]
        K=w.shape[-1];v=w[:,0];Q=np.zeros(n);lag=Q.copy();lin=Q.copy()
        for t in range(12):
            x=w[:,t];z=w[:,t+1];d=z-x
            width=(v+1/K)*np.sqrt(1/12+lag[:,None])
            grad=np.sign(x-v)*(1-(width/(width+abs(x-v)))**2)
            lin+=(lag<1)*(grad*d).sum(1)
            lag=Q
            Q=Q+(d*d/(x+z+2/K)).sum(1)
            slack=lin+36*np.minimum(1,np.sqrt(Q))+2/sqrt(12)-abs(z-v).sum(1)
            assert slack.min()>-1e-9
            rows.append((kind,t+1,n,slack.min(),(Q>=1).sum()))
    pd.DataFrame(rows,columns=['kind','end','n','min_slack','saturated']).to_csv('results/interval.csv',index=False)

def restarts():
    # Test the participation rule alone. Deliberately bypass the optimization.
    rows=[];save=anytime.solve
    try:
        for h in [1,2,6,16,50]:
            for delay in [1,4,17,500]:
                T=256
                ctrl=Stream(2,2,h);fees=[];bal=[];max_ratio=0;plays=[]
                ref=Reference(2,2,h)
                for t in range(T):
                    w=np.eye(2)[t%2]
                    anytime.solve=lambda *args:(w,0.,0)
                    x=2*w if t else 0*w
                    releases=[(t-delay,0.)] if t>=delay else []
                    a,r=ctrl.update(x,releases)
                    fees.append(a);bal.append(ctrl.C)
                    plays.append(r['play']);max_ratio=max(max_ratio,sum(fees)/(t+1))
                    # All outcomes are zero. Reserves are never refunded.
                    assert abs(sum(fees)-ctrl.spent)<1e-8 and max_ratio<=1
                v=abs(np.diff(np.vstack([np.zeros(2),bal]),axis=0)).max(1)
                assert np.all(v.cumsum()<=7*np.arange(1,T+1))
                rows.append([h,delay,sum(plays),sum(np.diff(plays)==1),max_ratio,v.sum()])
    finally:anytime.solve=save
    pd.DataFrame(rows,columns=['h','delay','plays','starts','max_ratio','variation']).to_csv('results/restarts.csv',index=False)

def potentials():
    rng=np.random.default_rng(1305);out=[]
    for k,h in product([1,2,3,7,23],[.01,.5,1.,3.5,17.,80.,200.]):
        t=np.arange(1,161);b=np.minimum(h,t);B=np.minimum(b*sqrt(k),np.sqrt(b*t))
        y=rng.uniform(-b,b,(512,len(t)))
        M=np.c_[np.zeros(len(y)),y.cumsum(1)]
        J=np.maximum.accumulate(M,axis=1)
        idx=np.maximum(0,t-2)
        l=np.maximum(0,1+(M[:,idx]-J[:,idx])/B)
        cost=(l*y+1.5*y*y/B).cumsum(1)+B/2
        assert (cost-J[:,1:]).min()>=-1e-8
        # Test all prefixes for the older constant-scale lemma as well.
        old=np.maximum(0,1+(M[:,idx]-J[:,idx])/B[-1])
        slack=(old*y+1.5*y*y/B[-1]).cumsum(1)+B[-1]/2-J[:,1:]
        assert slack.min()>=-1e-8
        out.append([k,h,slack.min(),(cost-J[:,1:]).min()])
    pd.DataFrame(out,columns=['k','h','fixed_min_slack','anytime_min_slack']).to_csv('results/record.csv',index=False)
def laws():
    # Finite priors restricted to the eight-round certificate. Verify the
    # variance argument on distributions with dependent signs and arrivals.
    import itertools
    S=np.array(list(itertools.product([-1,1],repeat=8)))
    doc=json.loads(gzip.open('../12/results/subset8.json.gz').read())
    n=8;idx=np.arange(n);V=np.repeat([float(F(d['price'])) for d in doc['known']],len(S))
    D=np.repeat(doc['schedules'],len(S),0)
    s=np.tile(S,(len(doc['schedules']),1));a=np.minimum(D+idx,n)
    histories=[np.unique(np.where(a<=t,s*a,0),axis=0,return_inverse=True)[1].ravel() for t in idx]
    paths=np.arange(len(s));rng=np.random.default_rng(131313);rows=[]
    for j in range(128):
        p=rng.exponential(size=len(s))**(1+j%8);p/=p.sum()
        Z=np.sign(s.sum(1));num=p@abs(s.sum(1))
        def cond(y,h):return (np.bincount(h,p*y)/np.bincount(h,p))[h]
        X=np.column_stack([cond(Z,h) for h in histories]+[Z])
        q=np.column_stack([cond((X[:,i+1]-X[:,i])**2,h) for i,h in enumerate(histories)])
        pref=np.c_[np.zeros(len(s)),q.cumsum(1)]
        mov=0;bound=0
        for i,h in enumerate(histories):
            num-=p@abs(cond(s[:,i],h))
            r=a[:,i];mov+=p@abs(X[paths,r]-X[:,i])
            bound+=sqrt(2)*p@np.sqrt(pref[paths,r]-pref[:,i])
        ratio=num/(2*p@V)
        assert num<=mov+1e-9 and mov<=bound+1e-9 and ratio<=21848/18311+1e-9
        rows.append([j,num,mov,bound,ratio])
    pd.DataFrame(rows,columns=['trial','numerator','motion','variance_bound','ratio']).to_csv('results/laws.csv',index=False,float_format='%.10g')
    print('laws',len(rows),max(x[-1] for x in rows))
if __name__=='__main__':counterexample();scalar();interval();potentials();restarts();laws()
