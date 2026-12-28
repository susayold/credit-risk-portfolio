"""Streaming implementation. Times passed to update are zero-based issue IDs.
No clock or calendar beyond the count of processed events is required.
"""
from math import ceil, sqrt
import numpy as np

class Ledger:
    """Dyadic forest. A node acts on c by min(c+offset, ceiling)."""
    def __init__(self,h,K):
        self.h=h
        self.K=K
        self.n=0
        self.node={}
        self.merges=0

    def put(self,i,fee):
        assert 0<=i<=self.n
        self.n=max(i+1,self.n)
        self.node[0,i]=(1-fee,self.h)
        level=0
        while (level,i^1) in self.node:
            a,x=self.node[level,i&~1]
            b,y=self.node[level,i|1]
            level+=1
            i//=2
            self.node[level,i]=(a+b,np.minimum(x+b,y))
            self.merges+=1

    def balance(self,endowment):
        c=np.full(self.K,endowment,dtype=float)
        start=0
        for level in reversed(range(self.n.bit_length())):
            if (self.n>>level)&1:
                u,v=self.node[level,start>>level]
                c=np.minimum(c+u,v)
                start+=1<<level
        return c

def solve(w,R,C,theta,lam,scale,anchor,width,tol):
    """Vertex or pairwise ascent. Only concave terms need a curvature budget."""
    L=theta*len(w)+0.5*lam*np.ptp(C)**2
    count=0
    while True:
        g=R-theta*np.log(w+1/len(w))-lam*(C@w)*C
        if len(anchor):
            d=w-anchor
            g+=scale*(np.sign(d)*(1-(width/(abs(d)+width))**2)).sum(0)
        j=g.argmax()
        gap=float(g[j]-w@g)
        if gap<=tol:return w,gap,count
        v=min(1.,gap/(2*L))
        i=np.argmin(np.where(w>0,g,np.inf))
        gain=g[j]-g[i]
        a=min(w[i],gain/(2*L))
        if a*(gain-L*a)>=v*(gap-L*v):
            w=w.copy()
            w[i]-=a
            w[j]+=a
        else:
            w=(1-v)*w
            w[j]+=v
        count+=1

class Stream:
    def __init__(self,K,m,h,local=True):
        self.local=local
        self.start=0
        self.past_merges=0
        assert K>=2 and m>=1 and h>=0
        self.m=m
        self.h=h
        self.k=K.bit_length()-1
        self.A=2*m
        self.scale=m+2*m*m
        self.ledger=Ledger(h,K)
        self.open={}
        self.w=np.ones(K)/K
        self.R=np.zeros(K)
        self.C=np.zeros(K)
        self.M=self.J=self.W=self.spent=0.
        self.play=False
        self.idle=0

    def update(self,x,releases):
        s=self.start+self.ledger.n+1
        m=self.m
        k=self.k
        b=min(self.h,s)
        B=min(b*sqrt(k),sqrt(b*s))
        assert len(x)==len(self.w) and min(x)>=0 and max(x)<=m+1e-8
        if self.local and not self.play:
            self.past_merges+=self.ledger.merges
            self.ledger=Ledger(self.h,len(x))
            self.start=s
        live=list(self.open.values())
        for i,z in releases:
            _,_,a,advice=self.open.pop(i)
            gain=abs(z)-abs(advice-z)
            self.R+=gain
            self.spent-=a-max(0.,abs(z-a)-abs(z))
            if i>=self.start:self.ledger.put(i-self.start,np.maximum(-gain,0))
        if self.start==s:
            C=np.full(len(x),b,dtype=float)
        else:
            self.ledger.put(s-1-self.start,x)
            C=self.ledger.balance(min(self.start,self.h))
        assert C.min()>=-1e-6
        self.idle=0 if self.play else self.idle+1
        warm=ceil(2*m)
        enough=s+1-self.spent-m*self.play>=m
        nxt=s>=warm and enough and (s==warm or self.play or
                                  self.idle>=2*(b+(0 if self.local else m*(len(self.open)+1))))
        theta=sqrt(s/k)+self.W/k
        lam=0.
        if b*k<=s:theta+=6*self.A*b/sqrt(k)
        else:lam=3*self.A/B
        slope=max(0,1+(self.M-self.J)/B) if B else 1.
        coef=self.R+self.A*slope*nxt*C
        anchors=[];widths=[]
        for i,(old,q,_,_) in self.open.items():
            if q<1:
                anchors.append(old)
                widths.append((old+1/len(old))*sqrt(1/(i+1)+q))
        w,gap,steps=solve(self.w,coef,C,theta,lam,self.scale,np.array(anchors),
                          np.array(widths),1/sqrt(s))
        assert min(w)>=-1e-12 and abs(w.sum()-1)<1e-8
        action=float(x@w) if self.play else 0.
        self.spent+=action
        assert self.spent<=s+1e-6
        record=dict(s=s,action=action,play=int(self.play),next=int(nxt),
                    steps=steps,gap=gap,scaled=gap*sqrt(s),theta=theta,lam=lam,
                    ratio=self.spent/s,lag=slope,active=len(anchors),mass=self.W)
        if s>1:
            e=np.sum((w-self.w)**2/(w+self.w+2/len(w)))
            for item in live:
                q=item[1]
                if q<1:self.W+=min(1.,sqrt(q+e))-sqrt(q)
                item[1]+=e
            self.M+=self.play*(w-self.w)@self.C
            self.J=max(self.J,self.M)
        self.open[s-1]=[w,0.,action,x.copy()]
        self.w=w;self.C=C;self.play=nxt
        return action,record
