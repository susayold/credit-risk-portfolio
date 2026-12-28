"""Check the small-cap reduction and the new one-sided GD13 ledger estimate."""
from small_cap import SmallCap
from anytime import Stream
import numpy as np
import pandas as pd
def arrivals(z,d):
    result=[[] for _ in z]
    for i,r in enumerate(np.arange(len(z))+d):
        if r<len(z):result[r].append((i,z[i]))
    return result
def check_low():
    rng=np.random.default_rng(1401)
    rows=[]
    for T in [1,13,48,103]:
        for K in [2,3,8,19]:
            for m in [1.,1.25,1.99,2.]:
                for mode,d in [('fast',np.ones(T,int)),('mix',rng.zipf(1.5,T).clip(1,T)),('none',np.full(T,T))]:
                    X=rng.uniform(size=(T,K))*m
                    X[:,0]=m
                    z=rng.choice([-1.,.1,1.,m],size=T)
                    ctrl=SmallCap(K,m)
                    a=[];gate=[];hi=0.;maxgap=0
                    for t,(x,release) in enumerate(zip(X,arrivals(z,d))):
                        v,on,spent,gap,_=ctrl.update(x,release)
                        a.append(v);gate.append(on)
                        costs=np.maximum(0,np.asarray(a)-2*np.maximum(z[:t+1],0))
                        q=np.where(np.arange(t+1)+d[:t+1]<=t,costs,a).sum()
                        assert abs(q-ctrl.cash)<1e-6 and q<=t+1+1e-6
                        hi=max(hi,q/(t+1));maxgap=max(maxgap,gap*np.sqrt(t+1))
                        assert on or spent>t+1-m-1e-7
                    g=abs(z)-abs(z-a)
                    assert np.all(np.maximum(-g,0)+g/2<=np.array(gate)+1e-8)
                    G=abs(z[:,None])-abs(z[:,None]-X)
                    gap0=np.maximum(0,np.cumsum(G*np.array(gate)[:,None],axis=0).max(1))-g.cumsum()
                    last=max(np.flatnonzero(~np.array(gate)),default=-1)
                    if last>=0:
                        back=sum(np.arange(last)+d[:last]>last)
                        assert T-sum(gate)<=m*(back+1)+(.5*gap0[last-1] if last else 0)+1e-6
                    assert maxgap<=1+1e-6
                    cut=(T+1)//2;Z=z.copy();D=d.copy()
                    late=np.arange(T)+d>=cut
                    D[late]=T+3;Z[late]=10
                    alt=SmallCap(K,m)
                    assert a[:cut]==[alt.update(x,e)[0] for x,e in zip(X,arrivals(Z[:cut],D[:cut]))]
                    rows.append([T,K,m,mode,hi,T-sum(gate),maxgap,G.sum(0).max()-g.sum()])
    df=pd.DataFrame(rows,columns=['T','K','m','delay','peak','skips','scaled_gap','regret'])
    df.to_csv('results/small.csv',index=False,float_format='%.11g')
    print('small',len(df),df['T'].sum(),df.peak.max(),df.scaled_gap.max())
def check_large():
    rng=np.random.default_rng(1402);rows=[]
    for K in [2,4,9]:
        for h in [.5,1.,3.,11.,40.,99.]:
            for mode in ['fast','none','mix']:
                T=77;m=2.5
                X=rng.random((T,K))
                if h>=1:
                    X[::2]=0;X[1::2]*=2
                z=rng.choice([0.,m],size=T)
                d={'fast':np.ones(T,int),'none':np.full(T,T),'mix':rng.zipf(1.5,T).clip(1,T)}[mode]
                ctrl=Stream(K,m,h);C=[];w=[];flags=[]
                for t,(x,ev) in enumerate(zip(X,arrivals(z,d))):
                    a,info=ctrl.update(x,ev);C.append(ctrl.C);w.append(ctrl.w);flags.append(info['next'])
                C=np.asarray(C);w=np.asarray(w);drop=(C[:-1]-C[1:]).max()
                assert drop<=m-1+1e-8
                k=K.bit_length()-1;s=np.arange(1,T+1);b=np.minimum(s,h);B=np.minimum(b*np.sqrt(k),np.sqrt(b*s))
                G=(abs(z[:,None])-abs(z[:,None]-X)).cumsum(0)
                peak=0
                for end in range(1,T+1):
                    n=sum((b[:end]*k)>s[:end])
                    if not n:continue
                    u=np.eye(K)[G[end-1].argmax()]
                    dw=np.diff(np.vstack([w[:end],u]),axis=0)[:n]
                    x=(C[:n]*dw).sum(1)
                    y=x*flags[:n]
                    u=(w[:n]*C[:n]).sum(1)
                    value=((y*y+2*u*x)/B[:n]).sum()
                    assert value<=4*m*B[n-1]+1e-8
                    peak=max(peak,value/B[n-1])
                rows.append([K,h,mode,drop,peak])
    df=pd.DataFrame(rows,columns=['K','h','delay','max_drop','weighted_ratio'])
    df.to_csv('results/ledger.csv',index=False,float_format='%.11g')
    print('ledger',len(df),df.max_drop.max(),df.weighted_ratio.max())
if __name__=='__main__':check_low();check_large()
