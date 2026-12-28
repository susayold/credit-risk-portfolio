"""Stage 12: real-arithmetic constructive policy and event-driven simulator.
Only the simulator and a posteriori audit can see the input arrays of future events.
"""
import numpy as np
import pandas as pd
from math import ceil,sqrt

def energy(a,b):
    return float(np.sum((a-b)**2/(a+b+2/len(a))))
def soft(z):
    # Exact maximizer (up to rounding) of a linear score minus shifted entropy.
    n=len(z);v=np.exp(z-z.max());u=np.sort(v)[::-1]
    c=(1+np.arange(1,n+1)/n)/np.cumsum(u)
    j=np.flatnonzero(c*u>1/n)[-1]
    x=np.maximum(0,c[j]*v-1/n)
    return x/x.sum()
def oracle(score,C,lam,theta,weight,anchors,widths,w,tol):
    # Negative quadratic coefficient is lam/2. Warm-start by up to 64
    # linearizations of the convex pending term. The FW fallback is certified.
    K=len(w);base=1/K
    def grad(v):
        if len(anchors)==0:return np.zeros(K)
        x=v-anchors
        return weight*(np.sign(x)*(1-(widths/(abs(x)+widths))**2)).sum(0)
    def affine_step(u):
        if not lam or C.max()==0:return soft(u/theta)
        lo=0.;hi=C.max()
        for _ in range(44):
            a=(lo+hi)/2;x=soft((u-lam*a*C)/theta)
            if x@C>a:lo=a
            else:hi=a
        return x
    warm=0;fw=0
    L=theta*K+lam*(C@C)
    if len(anchors):L+=2*weight*np.sum(1/np.min(widths,axis=1))
    while True:
        f=score+grad(w)
        g=f-lam*(C@w)*C-theta*np.log(w+base)
        j=np.argmax(g);gap=float(g[j]-g@w)
        if gap<=tol:return w,gap,warm,fw,grad(w)
        if warm<64:
            w=affine_step(f);warm+=1
        else:
            # Pairwise coordinate steps, with a certified FW step if the
            # coordinate step has a smaller guaranteed improvement.
            active=np.flatnonzero(w>0)
            l=active[np.argmin(g[active])]
            delta=g[j]-g[l];z=min(w[l],delta/(2*L))
            step=min(1.,gap/(2*L))
            if z*(delta-L*z)>=step*(gap-L*step):
                w=w.copy();w[l]-=z;w[j]+=z
            else:
                w=(1-step)*w;w[j]+=step
            fw+=1

class Causal:
    def __init__(self,K,T,m,h):
        self.K=K;self.T=T;self.m=m;self.b=b=min(T,h);self.k=k=K.bit_length()-1
        self.B=min(b*sqrt(k),sqrt(b*T));self.small=b*k<=T
        self.L=m+2*m*m;self.A=2*m
        self.base=sqrt(T/k)+(6*self.A*b/sqrt(k) if self.small else 0.)
        self.lam=0. if self.small else 3*self.A/self.B
        self.tol=1/sqrt(T);self.window=ceil(2*m)
        self.score=np.zeros(K);self.w=np.ones(K)/K
        self.C=np.zeros(K);self.fees=[];self.cash=[];self.pending={}
        self.W=0.;self.M=0.;self.maximum=0.;self.play=False
        self.gaplen=0;self.last_indicator=0
        self.logs=[]
    def issue(self,x,released):
        t=len(self.cash);m=self.m;b=self.b
        assert len(x)==self.K and min(x)>=0 and max(x)<=m+1e-8
        # At entry Energy sums already include through transition t-2.
        old=list(self.pending)
        for i,label in released:
            anchor,_,a=self.pending.pop(i)
            gains=abs(label)-abs(self.fees[i]-label)
            self.score+=gains
            self.fees[i]=np.maximum(-gains,0)
            self.cash[i]=max(0,abs(a-label)-abs(label))
        # Rebuild capped expert balances in issuance order.
        self.fees.append(x.copy())
        q=np.cumsum(1-np.asarray(self.fees),axis=0)
        ledger=q-np.maximum(np.maximum.accumulate(q,axis=0)-b,0)
        assert ledger.min()>=-2e-6
        C=ledger[-1]
        room=t+1-sum(self.cash)
        assert room>=1-1e-6
        if self.play:assert room>=m-1e-6
        self.gaplen=0 if self.play else self.gaplen+1
        # Shadow reservation m for current play ONLY in the next decision.
        shadow=room+1-m*int(self.play)
        enough=shadow>=m
        nxt=(t+1>=self.window and enough and
             (t+1==self.window or self.gaplen==0 or self.gaplen>=2*(b+m*(len(self.pending)+1))))
        if t+1==self.T:nxt=False
        eligible=[v for v in self.pending.values() if v[1]<1]
        anchors=np.array([v[0] for v in eligible])
        widths=np.array([sqrt(1/self.T+v[1])*(v[0]+1/self.K) for v in eligible])
        theta=self.base+self.W/self.k
        lag=1. if self.B==0 else max(0.,1+(self.M-self.maximum)/self.B)
        score=self.score+self.A*lag*int(nxt)*C
        w,gap,warm,fw,H=oracle(score,C,self.lam,theta,self.L,anchors,widths,self.w.copy(),self.tol)
        assert w.min()>=-1e-10 and abs(w.sum()-1)<1e-8
        a=float(w@x) if self.play else 0.
        # Charge the transition ending at w, including labels just released.
        if t:
            e=energy(self.w,w)
            for i in old:
                v=self._before[i]
                self.W+=min(1.,sqrt(v[1]+e))-min(1.,sqrt(v[1]))
                v[1]+=e
            self.M+=int(self.play)*float((w-self.w)@self.C)
            self.maximum=max(self.maximum,self.M)
        self.cash.append(a);self.pending[t]=[w.copy(),0.,a]
        self._before=self.pending.copy()
        log=dict(a=a,room=room,play=int(self.play),live=len(self.pending),W=self.W,
                 theta=theta,gap=gap,warm=warm,fw=fw,M=self.M,low=int(not enough))
        self.logs.append(log)
        self.w=w;self.C=C;self.play=nxt
        return a,w,C,H,lag

def simulate(E,z,d,h,m,audit=True):
    T,K=E.shape;ctrl=Causal(K,T,m,h);events=[[] for _ in range(T)]
    assert np.all(d>=1)
    for i,di in enumerate(d):
        if i+di<T:events[i+di].append(i)
    out=[ctrl.issue(x,[(j,z[j]) for j in events[t]]) for t,x in enumerate(E)]
    tr=pd.DataFrame(ctrl.logs)
    a,w,C,H,lag=map(np.asarray,zip(*out))
    gains=abs(z[:,None])-abs(z[:,None]-E);g=abs(z)-abs(z-a)
    prefix=0.;fee=np.maximum(-g,0);arr=np.arange(T)+d
    for i in range(T):
        q=np.where(arr<=i,fee,a)[:i+1].sum()
        prefix=max(prefix,q/(i+1));assert q<=i+1+1e-6
    reg=gains.sum(0).max()-g.sum()
    if audit:check_proof(ctrl,E,z,d,tr,w,C,H,lag,gains,reg)
    row=dict(prefix=prefix,regret=reg,skips=T-int(tr.play.sum()),warm=int(tr.warm.sum()),
             fw=int(tr.fw.sum()),gap=tr.gap.max(),tolerance=ctrl.tol,live=int(tr.live.max()))
    return a,row,tr

def check_proof(ctrl,E,z,d,tr,w,C,H,lag,gains,reg):
    T,K=E.shape;idx=np.arange(T);r=np.minimum(idx+d,T)
    u=np.eye(K)[np.argmax(gains.sum(0))]
    v=np.vstack([w,u]);dw=np.diff(v,axis=0)
    e=np.array([energy(x,y) for x,y in zip(v,v[1:])])
    Q=np.r_[0.,e.cumsum()]
    mass=np.minimum(1,np.sqrt(np.maximum(0,Q[r]-Q[idx])))
    D=abs(v[r]-w).sum()
    m=ctrl.m;b=ctrl.b;B=ctrl.B;L=ctrl.L;A=ctrl.A
    moves=np.r_[tr.play.values[1:],0]*(C*dw).sum(1)
    mart=max(0.,moves.cumsum().max())
    assert np.allclose(tr.M.values,np.r_[0.,moves.cumsum()[:-1]],atol=1e-6)
    assert D<=(dw*H).sum()/L+36*mass.sum()+2*sqrt(T)+1e-6
    skips=T-tr.play.sum()
    assert skips<=ctrl.window+2*(2*m+b+2*m*tr.live.max()+mart+m*D)+2*(b+m*tr.live.max())+3+1e-6
    if B:
        assert mart<=B/2+lag@moves+1.5*(moves@moves)/B+1e-6
    if not ctrl.small:
        s=(w*C).sum(1)
        assert moves@moves<=b*b+2*b*(1+2*m)*T-2*(s*((dw*C).sum(1))).sum()+1e-6
    assert abs(mass.sum()-ctrl.W)<=tr.live.iloc[-1]+1e-6
    R=np.zeros((T,K))
    for i in idx:
        if r[i]<T:R[r[i]]+=gains[i]
    R=R.cumsum(0)
    assert reg<=(dw*R).sum()+m*D+m*skips+1e-5
    coeff=R+H+(A*lag*np.r_[tr.play.values[1:],0]-ctrl.lam*(w*C).sum(1))[:,None]*C
    gap=coeff-tr.theta.values[:,None]*np.log(w+1/K)
    assert (gap.max(1)-(gap*w).sum(1)).max()<=ctrl.tol+1e-5
    assert (coeff*dw).sum()<=tr.theta.iloc[-1]*np.log(K)+sqrt(T)-.5*tr.theta.values@e+1e-5
