"""Online threshold policy. External issue IDs start at zero, clocks at one."""
from math import sqrt
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'13'))
from anytime import solve

class Prefix:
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
        self.state=max(-D,min(D,self.raw))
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

class Near:
    def __init__(self,K,m):
        assert 2<=m<=3 and K>=2
        self.m=m
        self.w=np.ones(K)/K
        self.k=K.bit_length()-1
        self.R=np.zeros(K)
        self.pending={}
        self.cash=self.W=0.
        self.dual=Prefix(m)

    def update(self,x,releases):
        x=np.array(x,dtype=float,copy=True)
        m=self.m
        s=self.dual.s+1
        assert x.shape==self.w.shape and min(x)>=0 and max(x)<=m
        old=list(self.pending.values())
        feedback=[]
        for i,z in releases:
            _,_,a,X,played=self.pending.pop(i)
            fee=max(0.,abs(z-a)-abs(z))
            self.cash-=a-fee
            if played:self.R+=(abs(z)-abs(z-X))/m
            feedback.append((i,(fee-1)*played))
        lam=m*self.dual.step(feedback)
        play=s-self.cash>=m
        anchors=[];widths=[]
        for i,(u,q,*_) in self.pending.items():
            if q<1:
                anchors.append(u)
                widths.append((u+1/len(u))*sqrt(1/(i+1)+q))
        w,gap,it=solve(self.w,self.R,np.zeros_like(self.w),sqrt(s/self.k)+self.W/self.k,
                  0.,1.,np.asarray(anchors),np.asarray(widths),1/sqrt(s))
        u=float(w@x)
        a=2*u/(2+lam) if play else 0.
        self.cash+=a
        assert self.cash<=s+1e-7 and gap<=1/sqrt(s)+1e-8
        if s>1:
            e=np.sum((w-self.w)**2/(w+self.w+2/len(w)))
            for v in old:
                q=v[1]
                self.W+=min(1.,sqrt(q+e))-min(1.,sqrt(q))
                v[1]+=e
        self.pending[s-1]=[w,0.,a,x,play]
        self.w=w
        return a,play,u,lam
