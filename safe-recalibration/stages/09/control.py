"""Stage 09. State never uses the actual outcome until the release event.
Rows are in beta units. Offline reference accepts a precomputed fractional cover.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'08'))
import variable as prev
import numpy as np
import pandas as pd
from geometry import geometry,timeout
def vec(x,z):
    g=np.abs(z)-np.abs(z-x)
    return np.concatenate((g,np.maximum(-g,0)),axis=-1)
def surrogate(x,R):
    # Piecewise affine. A zero artificial outcome is allowed. No actual label is used.
    s=np.unique(np.r_[0.,x/2,x])
    menu=np.vstack([np.zeros(2*len(x)),vec(x,s[:,None])])
    return menu[np.argmax(R@menu.T,axis=1)]
def control(E,z,d,h,m,mode,cover=None):
    T,K=E.shape;D=2*(K+1);lam=4*m
    assert mode in ('schedule','adaptive','keep')
    assert min(d)>=1 and E.min()>=-1e-9 and E.max()<=m+1e-7
    if mode=='schedule':
        assert cover is not None and np.allclose(cover.sum(0),1)
        R=np.zeros((len(cover),D))
    else:R=np.zeros((1,D))
    a=np.zeros(T);past=np.zeros((T,D));pending={};cost=np.zeros(T)
    c=np.zeros(K);X=np.zeros(K);U=P=0.;depth=offset=0.
    W=0;expired=set();potential=[];starts=[];ends=[];active=False
    log=[];fore=np.zeros((T,D));jumps=[];params=[]
    # d is only used to generate release events for the online variants.
    releases=[[] for _ in range(T)]
    for t,dd in enumerate(d):
        if t+dd<T:releases[t+dd].append(t)
    for t in range(T+1):
        if t<T:
            for j in releases[t]:
                y=z[j];cost[j]=prev.harm(a[j],y)
                part=pending.pop(j)
                if j not in expired:
                    truth=vec(np.r_[E[j],a[j]],y)
                    ii,ww,hat=part
                    R[ii]+=ww[:,None]*(truth-hat)
            live=[j for j in pending if j not in expired]
            W+=1+len(live)
            if mode=='adaptive':
                for j in live:
                    if t-j>2*np.sqrt(W):
                        expired.add(j);pending[j]=None
            offset=max(offset,cost[:t].sum()-P)
        depth=max(depth,-c.min())
        L=max(1,int(np.ceil(4*(h+depth))))
        A=max(2*lam*max(h,depth),np.sqrt(min(T,t+1)))
        B=m+offset+L+depth+A/lam
        w,v=prev.opt(X,c,B+P-t,lam,A)
        potential.append(w@X-U+lam*v*(P-t+w@c)-lam*(1-v)*B-A*(w@np.log((w*K).clip(1e-300))+v*v/2))
        params.append((A,B,L,depth,offset,v))
        if t==T:break
        u=w@E[t];room=t+1-cost[:t].sum()
        assert room>=1-1e-6
        if not active and u>room+1e-10:
            active=True;starts.append(t);gap=np.zeros(K);used=0.;begin=c.copy()
        inside=active
        a[t]=min(.5,u) if active else min(u,room)
        cost[t]=a[t]
        if active:
            gap+=abs(E[t]-a[t]);used+=a[t];n=t-starts[-1]+1
            Q=np.max(gap+lam*(used+h-begin-n))
            if Q<=1e-10:active=False;ends.append(t+1)
        x=np.r_[E[t],a[t]]
        if mode=='schedule':
            ii=np.flatnonzero(cover[:,t]>0);ww=cover[ii,t]
            assert all(not np.any(cover[ii,j]>0) for j in pending)
        else:ii=np.array([0]);ww=np.array([1.])
        hat=surrogate(x,R[ii]);est=ww@hat
        pending[t]=(ii,ww,hat)
        g,l=np.split(est,2);fore[t]=est
        X+=g[:-1];U+=g[-1];P+=l[-1];c=np.minimum(h,c+1-l[:-1])
        log.append((room,u,a[t],v,len(expired),len(pending)-1,len(pending)-1-sum(j in expired for j in pending),W,inside,A,B))
    # Post-hoc certificates. These checks see the full path; no action is recomputed from it.
    vecs=vec(np.column_stack([E,a]),z[:,None])
    err=np.max(abs((vecs-fore).cumsum(0)))
    diam=m*np.sqrt(5*(K+1))
    complexity=np.linalg.norm(cover,axis=1).sum() if mode=='schedule' else np.sqrt(2*W)+len(expired)
    assert err<=diam*complexity+1e-6
    assert depth<=2*err+1e-6
    norm=np.ones(T,bool)
    for j,start in enumerate(starts):
        end=ends[j] if j<len(ends) else T
        norm[start:end]=False
        if j<len(ends):
            jumps.append(potential[end]-potential[start])
            assert params[end][-1]>1-1e-7 and jumps[-1]<1e-5
    G=m*(1+2*lam)
    for j in np.flatnonzero(norm):
        assert potential[j+1]-potential[j]<=2*G*G/params[j][0]+1e-6
    regret=abs(a-z).sum()-abs(E-z[:,None]).sum(0).min()
    certificate=lam*B+A*np.log(K)+4*G**2*np.sqrt(T)+2*err+m*(L-1)
    assert regret<=min(m*T,certificate)+1e-6
    prefix=prev.check(a,z,d)
    info=dict(prefix=prefix,regret=regret,expires=len(expired),triggers=len(starts),complete=len(ends),max_jump=max(jumps,default=np.nan),depth=depth,offset=offset,err=err,W=W,certificate=certificate)
    return a,info,pd.DataFrame(log,columns=['room','u','a','v','expired','pending','tracked','W','in_block','A','B'])
