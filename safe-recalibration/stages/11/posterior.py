"""Finite-prior best-expert posterior experiment, not a distribution-free solver."""
import numpy as np,pandas as pd
from itertools import product
def ledger(q,h,K):
    c=np.zeros(K)
    for f in q:c=np.minimum(h,c+1-f)
    assert min(c)>=-1e-8
    return c
def panel(K,T,h,seed,m=8):
    rng=np.random.default_rng(seed)
    # A public binary tree. The delay is correlated with the hidden bit.
    bits=np.array(list(product((0,1),repeat=7)))
    N=len(bits);idx=np.arange(T);k=np.arange(K)
    y=8.*bits[:,idx%7]
    d=np.where(bits[:,(idx+3)%7],1+idx%4,4+idx%8)
    if m==2:
        d[:,:18]=1;y[:,:18]=0.
    req=rng.uniform(0,m,(T,K));req[:,0]=1.;req[:,1]=(idx%4==3)*min(6,m)
    if m==2:req[:18]=0.25
    prop=np.empty((N,T,K));cost=prop.copy();credit=prop.copy()
    arrival=idx+d
    group=np.zeros((T+1,N),int)
    def harm(x,z):return np.maximum(x-2*z,0)
    for t in idx:
        _,group[t]=np.unique(np.where(arrival<=t,1+y+16*arrival,0),axis=0,return_inverse=True)
        # The release time is itself observable.
        for l in range(N):
            q=np.where((arrival[l,:t]<=t)[:,None],cost[l,:t],prop[l,:t])
            u=np.minimum(req[t],1+ledger(q,h,K))
            prop[l,t]=u;cost[l,t]=harm(u,y[l,t]);credit[l,t]=ledger([*q,u],h,K)
    group[-1]=np.arange(N)
    gain=np.abs(y[:,:,None])-np.abs(prop-y[:,:,None])
    J=gain.sum(1).argmax(1)
    w=np.zeros((N,T+1,K));I=np.zeros((N,T))
    for t in range(T+1):
        for r in np.unique(group[t]):
            mask=group[t]==r
            w[mask,t]=np.bincount(J[mask],minlength=K)/mask.sum()
            if t<T:assert np.allclose(prop[mask,t],prop[mask,t][0])
    for t in idx:
        for r in np.unique(group[t]):
            mask=group[t]==r
            assert np.allclose(w[mask,t+1].mean(0),w[mask,t][0])
            I[mask,t]=(w[mask,t+1]*np.log(w[mask,t+1].clip(1e-100)/w[mask,t].clip(1e-100))).sum(1).mean()
    assert I.sum(1).mean()<=np.log(K)+1e-9
    rows=[]
    for l in range(N):
        end=np.minimum(arrival[l],T)
        D=abs(w[l,end]-w[l,:T]).sum()
        H=sum(min(1,np.sqrt(I[l,i:end[i]].sum())) for i in idx)
        prev=np.zeros(K);skip=0;act=np.zeros(T);total=0;M=0.;Mmax=0.;peak=0
        b=np.array([((idx<t)&(arrival[l]>=t)).sum() for t in idx])
        peak=b.max()
        for t in idx:
            observed=arrival[l,:t]<t
            room=t+1-np.where(observed,harm(act[:t],y[l,:t]),act[:t]).sum()
            play=room>=m and (skip==0 or skip>=2*(h+m*b[t]))
            if play:
                act[t]=w[l,t]@prop[l,t]
                if t:M+=(w[l,t]-w[l,t-1])@prev
                skip=0
            else:skip+=1;total+=1
            assert act[t]<=room+1e-7
            Mmax=max(Mmax,abs(M))
            prev=credit[l,t]
        assert total<=2*(m*(1+peak)+Mmax+m*D)+2*(h+m*peak)+2+1e-6
        R=gain[l].sum(0).max()-(abs(y[l])-abs(y[l]-act)).sum()
        rows.append([D,H,Mmax,total,R])
    D,H,M,S,R=np.mean(rows,axis=0)
    assert D<=5*H+1e-7 and M<=2*h*np.sqrt(2*np.log(K))+1e-7
    assert R<=m*(D+S)+1e-7
    return dict(m=m,K=K,T=T,h=h,paths=N,info=I.sum(1).mean(),motion=D,local=H,transform=M,skips=S,regret=R)
if __name__=='__main__':
    x=pd.DataFrame(panel(K,48,h,110+K,m) for K in [2,4,8,16,32] for h in [0,4,16] for m in [2,8])
    x.to_csv('results/posterior.csv',index=False)
    print(x.round(4))
