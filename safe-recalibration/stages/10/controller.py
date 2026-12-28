"""Stage 10 controller. Budget, optimizer and recovery tests follow GD9."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'09'))
from control import np,pd,prev,surrogate,vec
from correction import Correction
def run_control(E,z,d,h=12,m=13,audit=False):
    T,K=E.shape;D=2*(K+1);lam=4*m
    assert min(d)>=1 and E.min()>=-1e-9 and E.max()<=m+1e-7
    engine=Correction(D)
    a=np.zeros(T);pending={};cost=np.zeros(T)
    c=np.zeros(K);X=np.zeros(K);U=P=0.;depth=offset=0.
    potential=[];starts=[];ends=[];active=False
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
                truth=vec(np.r_[E[j],a[j]],y)
                engine.settle(j,truth-part)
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
        direction=engine.choose(t,np.r_[2*x,x])
        est=surrogate(x,direction[None,:])[0]
        pending[t]=est
        g,l=np.split(est,2);fore[t]=est
        X+=g[:-1];U+=g[-1];P+=l[-1];c=np.minimum(h,c+1-l[:-1])
        log.append((room,u,a[t],v,len(pending)-1,inside,A,B))
    # Post-hoc certificates. These checks see the full path; no action is recomputed from it.
    vecs=vec(np.column_stack([E,a]),z[:,None])
    err=np.max(abs((vecs-fore).cumsum(0)))
    extra=engine.audit(vecs-fore,d,audit)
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
    info=dict(prefix=prefix,regret=regret,triggers=len(starts),complete=len(ends),max_jump=max(jumps,default=np.nan),depth=depth,offset=offset,err=err,certificate=certificate,**extra)
    return a,info,pd.DataFrame(log,columns=['room','u','a','v','pending','in_block','A','B'])
