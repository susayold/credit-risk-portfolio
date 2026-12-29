"""GD18 rational variant. Standard library only. No binary64 arithmetic in the decisions."""
from fractions import Fraction as Q
from math import isqrt
from itertools import chain

def dot(u,v):return sum((x*y for x,y in zip(u,v)),Q(0))
def gain(x,z):return min(x,2*max(0,z)-x)
def floor_grid(x,M):return Q((x*M).__floor__(),M)
def up(x,M=1):
    """Upper dyadic square root."""
    x=Q(x)
    a=x.numerator*M*M
    b=x.denominator
    v=isqrt(a//b)
    return Q(v+int(v*v*b<a),M)

def expo(x,N,M):
    """Approximate exp(-x), x>=0. Exact integer and fraction operations."""
    assert x>=0
    if not x:return Q(1)
    n=8*(x.__ceil__()+M.bit_length()+1)
    v=Q(1)
    for i in range(n,0,-1):v=1+x*v/i
    return floor_grid(1/v,M)

def entropy_deriv(x,K):
    a=1+K*x
    j=a.__floor__().bit_length()-1
    return j+a/(1<<j)-1

def smooth(d,a):
    v=1-(a/(abs(d)+a))**2
    return v if d>=0 else -v

def exchange(w,R,theta,scale,openings,M,s):
    K=len(w);tol=1/up(s)
    w=list(w);steps=0
    while True:
        g=[R[j]-theta*entropy_deriv(w[j],K)+scale*sum(
            smooth(w[j]-u[j],a*(u[j]+Q(1,K))) for u,a in openings) for j in range(K)]
        j=max(range(K),key=g.__getitem__)
        if g[j]-dot(w,g)<=tol:return tuple(w),steps
        i=min((i for i in range(K) if w[i]),key=g.__getitem__)
        b=min(w[i],floor_grid((g[j]-g[i])/(4*K*theta),M))
        assert b>0
        w[i]-=b;w[j]+=b
        steps+=1

def prefix(upper,theta,m,peak,raw,opening,s):
    H=theta+m*peak+2
    state=min(H,raw) if upper else max(-H,min(H,raw))
    def grad(x):return state-theta*x+m*sum(smooth(x-u,a) for u,a in opening)
    lo=Q(0);hi=Q(1)
    if grad(lo)<=0:return lo,state
    if grad(hi)>=0:return hi,state
    while True:
        p=(lo+hi)/2
        g=grad(p)
        if abs(g)<=1/up(s):return p,state
        if g>0:lo=p
        else:hi=p

def replay(charges,K,h):
    c=[h]*K
    for f in charges:
        c=[min(h,b+1-a) for b,a in zip(c,f)]
        assert min(c)>=0
    return tuple(c)

class BitPolicy:
    """Fixed phase length N. Inputs should be int, Fraction or exact decimal strings."""
    def __init__(self,K,h,e,N):
        self.N=N;self.k=k=K.bit_length()-1;self.K=K
        self.e=e=Q(e);self.m=2+e;self.h=h=Q(h)
        assert K>=2 and N>=1 and h>=0 and 0<=e<=1
        self.kind='large' if e==0 or h>=e*N else ('small' if h*k<=e*N else 'middle')
        self.B=h*up(k) if self.kind=='small' else 8*max(1,up(e*h*N))
        self.M=M=1<<(512*K*(N+1)**3).bit_length()
        self.w=tuple(Q(M//K+int(i<M%K),M) for i in range(K))
        self.p=self.dual=self.cash=self.Y=self.J=self.S=self.top=Q(0)
        self.live={};self.R=[Q(0)]*K;self.peak=0;self.steps=0
        self.C=(h,)*K;self.charges=[]
        self.n=0;self.W=self.Wd=Q(0)
    def update(self,x,releases):
        self.n+=1;s=self.n
        K,h,m,k,e,M=self.K,self.h,self.m,self.k,self.e,self.M
        large=self.kind=='large'
        x=tuple(map(Q,x))
        assert len(x)==K and 0<=min(x)<=max(x)<=m and s<=self.N
        old=list(self.live.values());dual=self.dual
        for i,z in sorted(releases):
            z=Q(z)
            u,p,a,X,played,_,_=self.live.pop(i)
            f=max(0,-gain(a,z))
            self.cash+=f-a
            if played:dual+=f-1
            if played or not large:
                self.R=[r+gain(v,z)/(m if large else 1) for r,v in zip(self.R,X)]
            if not large:
                F=tuple(max(0,-gain(v,z)) for v in X)
                self.charges[i]=F
                if self.kind=='middle':self.Y+=dot(u,F)-dot(u,X)
        self.peak=max(self.peak,len(self.live)+1)
        op=[];od=[]
        for i,(u,p,_,__,___,q,t) in self.live.items():
            if q<1:op.append((u,up(Q(1,i+1)+q,M)))
            if t<1:od.append((p,up(Q(1,i+1)+t,M)))
        p,self.dual=prefix(not large,up(s,M)+self.Wd,m,self.peak,dual,od,s)
        play=(s-self.cash>=m)
        alpha=Q(0);slope=Q(0)
        oldC=self.C
        theta=up(Q(s if large else self.N,k),M)+self.W/k
        if not large:
            prior=replay(self.charges,K,h)
            self.charges.append(x)
            self.C=tuple(min(h,b+1-a) for b,a in zip(prior,x))
            assert min(self.C)>=0
            if self.kind=='small':
                slope=max(Q(0),1+(self.S-self.top)/self.B) if h else Q(0)
                theta+=6*e*h/up(k)
            else:
                slope=expo((self.J-self.Y)/self.B,self.N,M)
        vec=[r+e*slope*b for r,b in zip(self.R,self.C)]
        w,n=exchange(self.w,vec,theta,1 if large else 12,op,M,s)
        self.steps+=n
        u=dot(w,x)
        if self.kind=='middle':
            alpha=slope*dot(w,prior)/self.B
            self.Y+=u-1;self.J=max(self.J,self.Y)
        v=(1-e*alpha/2)*u
        a=(2*u/(2+m*p) if large else max(Q(0),v-4*p)) if play else Q(0)
        self.cash+=a
        assert 0<=a<=max(x) and self.cash<=s
        if s>1:
            if self.kind=='small':
                self.S+=dot(w,oldC)-dot(self.w,oldC)
                self.top=max(self.top,self.S)
            energy=sum((b-c)**2/(b+c+Q(2,K)) for b,c in zip(w,self.w))
            d=(p-self.p)**2
            for item in old:
                q,t=item[-2:]
                self.W+=min(1,up(q+energy,M))-min(1,up(q,M))
                self.Wd+=min(1,up(t+d,M))-min(1,up(t,M))
                item[-2:]=[q+energy,t+d]
        self.live[s-1]=[w,p,a,x,play,Q(0),Q(0)]
        self.p=p;self.w=w
        return a

def certificate(ends,k):
    t=len(ends)
    if t<=k:return Q(t),0
    M=1<<(512*k*t*t).bit_length()
    p=[Q(1,t)]*t
    def fg(x):
        c=[Q(0)]
        for a in x:c.append(c[-1]+a)
        diff=[Q(0)]*(t+1);v=Q(0)
        for i,end in enumerate(ends):
            u=k*(c[end]-c[i])+Q(1,16*t)
            v+=up(u/(1+u),M)
            b=Q(k,2)*up(1/(u*(1+u)**3),M)
            diff[i]+=b;diff[end]-=b
        from itertools import accumulate
        return v,list(accumulate(diff[:-1]))
    it=0
    while True:
        f,g=fg(p)
        j=max(range(t),key=g.__getitem__)
        gap=g[j]-dot(p,g)
        if gap<=up(t)/4:
            return min(Q(t),Q(3,2)*(f+gap+Q(1,64))),it
        step=Q(1)
        while True:
            z=[(1-step)*v for v in p];z[j]+=step
            _,a=fg(z)
            if a[j]-dot(p,a)>=gap/2:break
            step/=2
        p=z;it+=1

def length(R,k,h,e):
    lo=1;hi=R*R+1
    while hi>lo+1:
        n=(lo+hi)//2
        if min(n*n,k*n)<=R*R and min((e**2*n)**2,e**2*h*h*k,e**3*h*n)<=R*R:lo=n
        else:hi=n
    return lo

class BitAnytime:
    def __init__(self,K,h,e):
        self.K=K;self.k=K.bit_length()-1
        self.h=Q(h);self.e=Q(e)
        self.ends=[];self.R=0;self.phases=0;self.iterations=0
    def update(self,x,releases):
        t=len(self.ends)+1
        releases=list(releases)
        for i,_ in releases:
            assert 0<=i<t-1 and self.ends[i] is None
            self.ends[i]=t-1
        self.ends.append(None)
        g,it=certificate([t if j is None else j for j in self.ends],self.k)
        self.iterations+=it
        h,e,k=self.h,self.e,self.k
        u2=min((e**2*t)**2,e**2*h*h*k,e**3*h*t)
        if self.R<g or self.R**2<u2:
            self.R=max(1,self.R)
            while self.R<g or self.R**2<u2:self.R*=2
            self.start=t-1;self.phases+=1
            self.model=BitPolicy(self.K,h,e,length(self.R,k,h,e))
        return self.model.update(x,[(i-self.start,z) for i,z in releases if i>=self.start])
