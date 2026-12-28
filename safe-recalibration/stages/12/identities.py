"""Independent replay of lag indices and a stress test for the price upper proof."""
from audit import *
def reconstruct():
    rng=np.random.default_rng(484)
    rows=[]
    for K in (2,5,17,65):
        for b in (0,1,11,41):
            for mode in ('fast','mixed','none'):
                T=41;m=2;idx=np.arange(T)
                d={'fast':np.ones(T,int),'mixed':rng.integers(1,9,T),'none':np.full(T,T)}[mode]
                z=rng.choice([0.,1.5],T);E=rng.uniform(size=(T,K))
                if b>=1:E[::2]=0;E[1::2]*=2
                ctrl=Causal(K,T,m,b)
                path=[ctrl.issue(E[t],[(i,z[i]) for i in idx[idx+d==t]]) for t in idx]
                a,w,C,H,lag=map(np.asarray,zip(*path));P=np.array([x['play'] for x in ctrl.logs]+[0])
                e=((np.diff(w,axis=0)**2)/(w[1:]+w[:-1]+2/K)).sum(1)
                M=np.r_[0.,np.cumsum((np.diff(w,axis=0)*C[:-1]).sum(1)*P[1:T])]
                errors=[]
                for t in idx:
                    bal=np.zeros(K)
                    for i in range(t+1):
                        fee=E[i] if i+d[i]>t else np.maximum(0,E[i]-2*z[i])
                        bal=np.minimum(b,bal+1-fee)
                    width=0;vec=np.zeros(K)
                    for i in range(t):
                        q=e[i:max(0,min(i+d[i],t-1))].sum()
                        width+=min(1,sqrt(q))
                        if i+d[i]>t and q<1:
                            v=w[t]-w[i];u=sqrt(1/T+q)*(w[i]+1/K)
                            vec+=v*(abs(v)+2*u)/(abs(v)+u)**2
                    j=max(0,t-1)
                    slope=max(0,1+(M[j]-M[:j+1].max())/ctrl.B) if b else 1.
                    errors.extend([np.max(abs(bal-C[t])),np.max(abs(ctrl.L*vec-H[t])),
                                   abs(ctrl.base+width/ctrl.k-ctrl.logs[t]['theta']),abs(slope-lag[t])])
                assert max(errors)<1e-7
                rows.append([K,b,mode,max(errors)])
    pd.DataFrame(rows,columns=['K','h','mode','max_error']).to_csv('results/lag.csv',index=False,float_format='%.3g')
    print('lag',len(rows),max(x[-1] for x in rows))
def laws():
    # Finite priors restricted to the eight-round certificate. Verify the
    # variance argument on distributions with dependent signs and arrivals.
    import itertools
    S=np.array(list(itertools.product([-1,1],repeat=8)))
    doc=json.loads(gzip.open('results/subset8.json.gz').read())
    n=8;idx=np.arange(n);V=np.repeat([float(F(d['price'])) for d in doc['known']],len(S))
    D=np.repeat(doc['schedules'],len(S),0)
    s=np.tile(S,(len(doc['schedules']),1));a=np.minimum(D+idx,n)
    histories=[np.unique(np.where(a<=t,s*a,0),axis=0,return_inverse=True)[1].ravel() for t in idx]
    paths=np.arange(len(s));rng=np.random.default_rng(121212);rows=[]
    for j in range(64):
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
            bound+=2*p@np.sqrt(pref[paths,r]-pref[:,i])
        ratio=num/(2*p@V)
        assert num<=mov+1e-9 and mov<=bound+1e-9 and ratio<=21848/18311+1e-9
        rows.append([j,num,mov,bound,ratio])
    pd.DataFrame(rows,columns=['trial','numerator','motion','variance_bound','ratio']).to_csv('results/laws.csv',index=False,float_format='%.10g')
    print('laws',len(rows),max(x[-1] for x in rows))
if __name__=='__main__':reconstruct();laws()
