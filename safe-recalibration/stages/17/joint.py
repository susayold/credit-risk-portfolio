"""GD17. Floating-point reference for the deterministic real-arithmetic policy.
Input IDs are zero-based. Pass all arrivals before each new issue.
"""
import sys
from pathlib import Path
from math import sqrt,exp,floor
import numpy as np
for d in ('13','15'):
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/d))
from anytime import solve, Ledger
from near import Near

class UpperOnly:
    def __init__(self,m):
        self.m=m
        self.state=self.W=self.peak=self.p=0.
        self.live={}
        self.s=0

    def step(self,arrivals):
        self.s+=1
        s=self.s
        old=list(self.live.values())
        z=sum(y for i,y in arrivals)
        for i,_ in arrivals:
            del self.live[i]
        theta=sqrt(s)+self.W
        self.peak=max(self.peak,1+len(self.live))
        D=theta+self.m*self.peak+2
        self.raw=self.state+z
        self.state=min(D,self.raw)
        active=[(p,1/(i+1)+q) for i,(p,q) in self.live.items() if q<1]
        def grad(p):
            return self.state-theta*p+self.m*sum((p-u)/sqrt((p-u)**2+v) for u,v in active)
        if grad(0)<=0:p=0.
        elif grad(1)>=0:p=1.
        else:
            lo,hi=0.,1.
            for _ in range(64):
                p=(lo+hi)/2
                g=grad(p)
                if abs(g)<1e-10:break
                if g>0:lo=p
                else:hi=p
        self.gap=max(-p*grad(p),(1-p)*grad(p))
        assert self.gap<=1/sqrt(s)+1e-9
        if self.raw>D:assert p==1.
        if self.raw< -D:assert p==0.
        e=(p-self.p)**2
        for entry in old:
            q=entry[1]
            self.W+=min(1.,sqrt(q+e))-min(1.,sqrt(q))
            entry[1]+=e
        self.p=p
        self.live[s-1]=[p,0.]
        return p

def fee(z,x):
    return np.maximum(0.,x-2*max(z,0.))

def terms(N,k,h,e):
    return (e*h*sqrt(k),e*sqrt(e*h*N),e*e*N)
def mode(N,k,h,e):
    if e==0 or h>=e*N:return 'large'
    return 'small' if h*k<=e*N else 'middle'

class Joint:
    """Length-N policy. Bounds hold when experts start full. No schedule input."""
    def __init__(self,K,h,e,N):
        assert 0<=e<=1 and K>=2 and h>=0 and N>=1
        self.k=K.bit_length()-1
        self.N=N;self.h=h;self.e=e;self.m=2+e
        self.kind=mode(N,self.k,h,e)
        self.it=0;self.peak=0;self.s=0;self.events=0
        if self.kind=='large':
            self.base=Near(K,2+e)
            return
        self.B=(h*sqrt(self.k) if self.kind=='small' else 8*max(1,sqrt(e*h*N)))
        self.ledger=Ledger(h,K)
        self.C=np.full(K,h,dtype=float)
        self.dual=UpperOnly(self.m)
        self.Y=self.J=self.W=self.cash=0.
        self.M=self.record=0.
        self.w=np.ones(K)/K
        self.R=np.zeros(K)
        self.pending={}
        self.events=0
        self.maxslack=0.
    def event(self,d,c0,c1,price,defect=0.):
        # Numerical audit of a single fee event under the current weights.
        old=self.Y;rec=self.J
        self.Y+=d;self.J=max(self.Y,rec)
        z=float(self.w@c0);zp=float(self.w@c1)
        assert zp<=z-d+defect+1e-7
        diff=self.J-rec+exp((self.Y-self.J)/self.B)*(self.B+zp)-exp((old-rec)/self.B)*(self.B+z)-price*d-defect
        self.maxslack=max(self.maxslack,diff)
        assert diff<=1e-7*(1+self.B)
        self.events+=1
    def update(self,x,releases):
        x=np.array(x,dtype=float,copy=True)
        releases=sorted(releases)
        self.s+=1;s=self.s
        assert s<=self.N
        if self.kind=='large':
            a,self.play,u,self.mu=self.base.update(x,releases)
            self.cash=self.base.cash;self.w=self.base.w
            self.peak=max(self.peak,len(self.base.pending))
            return a
        assert x.shape==self.w.shape and min(x)>=0 and max(x)<=self.m
        old=list(self.pending.values())
        feedback=[];refunds=[]
        for i,z in releases:
            w0,_,a,X,played,alpha=self.pending.pop(i)
            f=float(fee(z,a))
            self.cash-=a-f
            feedback.append((i,(f-1)*played))
            self.R+=abs(z)-abs(X-z)
            F=fee(z,X);v=X-F
            prev=self.C;self.ledger.put(i,F)
            self.C=self.ledger.balance(self.h)
            refunds.append((prev,self.C,v,w0,alpha))
        self.mu=4*self.dual.step(feedback)
        self.play=s-self.cash>=self.m
        prior=self.C
        self.ledger.put(s-1,x)
        self.C=self.ledger.balance(self.h)
        assert min(self.C)>=-1e-7
        k=self.k;eps=self.e
        theta=sqrt(self.N/k)+self.W/k
        if self.kind=='middle':
            preY=self.Y-sum(float(w0@v) for _,_,v,w0,_ in refunds)
            slope=exp((preY-self.J)/self.B)
        else:
            slope=max(0.,1+(self.M-self.record)/self.B) if self.B else 0.
            theta+=6*eps*self.h/sqrt(k)
        anchors=[];widths=[]
        for i,(w0,q,*_) in self.pending.items():
            if q<1:
                anchors.append(w0)
                widths.append((w0+1/len(w0))*sqrt(1/(i+1)+q))
        vec=self.R+eps*slope*self.C
        w,gap,its=solve(self.w,vec,np.zeros_like(x),theta,0.,12.,np.array(anchors),np.array(widths),1/sqrt(s))
        self.it+=its;self.gap=gap
        assert gap<=1/sqrt(s)+1e-7
        if s>1:
            energy=np.sum((w-self.w)**2/(w+self.w+2/len(w)))
            for item in old:
                q=item[1]
                self.W+=min(1,sqrt(q+energy))-min(1,sqrt(q))
                item[1]+=energy
            self.M+=float(self.lastC@(w-self.w))
            self.record=max(self.record,self.M)
        self.lastC=self.C
        self.w=w
        self.alpha=0.
        if self.kind=='middle':
            self.pair=[]
            for c0,c1,v,w0,alpha in refunds:
                tilt=exp((self.Y-self.J)/self.B)
                price=tilt*(w@c0)/self.B
                self.pair.append((price,alpha,float(np.sum(abs(w-w0)))))
                self.event(-float(w0@v),c0,c1,price,self.m*float(np.sum(abs(w-w0))))
            assert abs(preY-self.Y)<1e-7
            self.alpha=slope*float(w@prior)/self.B
            self.event(float(w@x)-1,prior,self.C,self.alpha)
        self.virtual=(1-eps*self.alpha/2)*float(w@x)
        a=max(0.,self.virtual-self.mu) if self.play else 0.
        self.cash+=a
        assert self.cash<=s+1e-7
        self.pending[s-1]=[w,0.,a,x,self.play,self.alpha]
        self.peak=max(self.peak,len(self.pending))
        return a

def gamma_cert(ends,k):
    """Upper certificate for prefix complexity. ends[i] is exclusive, at most t."""
    t=len(ends)
    if t<=k:return float(t),0
    ends=np.asarray(ends,dtype=int)
    p=np.full(t,1/t)
    tol=sqrt(t)/4
    def value(p):
        c=np.r_[0.,np.cumsum(p)]
        u=k*(c[ends]-c[:-1])+1/(16*t)
        s=np.sqrt(u/(1+u))
        f=float(s.sum())
        a=k/(2*s*(1+u)**2)
        g=np.cumsum(a-np.bincount(ends,weights=a,minlength=t+1)[:t])
        return f,g
    it=0
    while True:
        f,g=value(p)
        j=int(np.argmax(g))
        gap=g[j]-p@g
        if gap<=tol:
            return min(float(t),sqrt(2)*(f+gap)),it
        step=1.
        while True:
            z=p*(1-step);z[j]+=step
            if value(z)[0]>=f+step*gap/2:break
            step*=.5
        p=z;it+=1

def phase_length(R,k,h,e):
    lo=1;hi=R*R+1
    while lo+1<hi:
        n=(lo+hi)//2
        if min(n,sqrt(k*n))<=R and min(terms(n,k,h,e))<=R:lo=n
        else:hi=n
    return lo

class Anytime:
    """Restart at observable dyadic levels. Old phase income is never spent again."""
    def __init__(self,K,h,e):
        self.K=K;self.k=K.bit_length()-1;self.h=h;self.e=e
        self.ends=[];self.R=0;self.history=[];self.cert_steps=0
    def update(self,x,releases):
        releases=list(releases)
        t=len(self.ends)+1
        for i,z in releases:
            assert 0<=i<t-1 and self.ends[i] is None
            self.ends[i]=t-1
        self.ends.append(None)
        gamma,steps=gamma_cert([t if a is None else a for a in self.ends],self.k)
        self.cert_steps+=steps
        target=max(gamma,min(terms(t,self.k,self.h,self.e)))
        if self.R<target:
            self.R=max(1,self.R)
            while self.R<target:self.R*=2
            self.start=t-1
            N=phase_length(self.R,self.k,self.h,self.e)
            self.policy=Joint(self.K,self.h,self.e,N)
            self.history.append((t,self.R,N,self.policy.kind))
        return self.policy.update(x,[(i-self.start,z) for i,z in releases if i>=self.start])
