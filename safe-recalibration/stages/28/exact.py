"""Anytime rational event learner. Indices passed by users start at zero.
Both movement books represent the same dyadic quantization. No floats."""
from fractions import Fraction as Q
from math import isqrt
from heapq import heappush,heappop
from collections import Counter
from functools import lru_cache

def dot(a,b):return sum((x*y for x,y in zip(a,b)),Q())
def gain(x,z):return min(x,2*max(Q(),z)-x)
def ceilroot(x):
    x=Q(x);n=isqrt(x.numerator//x.denominator)
    return n+int(n*n<x)
def upper(e,t):
    if not e:return Q()
    m=1<<((t+1)**6).bit_length()
    return Q(-(-e.numerator*m//e.denominator),m)
def width(x):
    # Smallest power of two with square >= x.
    r=(x.numerator.bit_length()-x.denominator.bit_length())//2
    y=Q(2)**r
    return 2*y if y*y<x else y
def slope(x,b):
    if not x:return Q()
    v=1-(b/(b+abs(x)))**2
    return v if x>0 else -v

class Scan:
    """Slow book. Reconstruct all pending widths at every query."""
    def __init__(self):
        self.live={};self.fixed=Q();self.visits=0;self.changes=0
    def add(self,t,u):
        self.live[t]=[u,Q(),True]
    def exclude(self,t):self.live[t][2]=False
    def read(self):
        val=self.fixed;op=[]
        for t,(u,q,enabled) in self.live.items():
            b=width(q+Q(1,t));val+=min(1,b)
            if enabled and q<1:op.append((u,b,1))
        self.visits+=len(self.live)
        return val,op
    def move(self,e,done):
        for item in self.live.values():item[1]+=e
        for t in done:
            _,q,_=self.live.pop(t)
            self.fixed+=min(1,width(q+Q(1,t)))

class Queue:
    """A root breakpoint is strict. Saturation is inclusive. The sum retains
    a departed anchor's final capped width; stale heap entries are harmless."""
    def __init__(self):
        self.P=self.val=Q();self.live={};self.heap=[];self.groups=Counter()
        self.visits=self.changes=0
    def group(self,u,b,change):
        self.groups[u,b]+=change
        if not self.groups[u,b]:del self.groups[u,b]
    def schedule(self,t):
        u,base,b,on=self.live[t]
        crossing=b*b-Q(1,t)
        heappush(self.heap,(base+min(1,crossing),int(crossing<1),t))
    def add(self,t,u):
        b=width(Q(1,t))
        self.live[t]=[u,self.P,b,True];self.group(u,b,1)
        self.val+=b;self.schedule(t)
    def exclude(self,t):
        if t in self.live:
            u,base,b,on=self.live[t];assert on
            self.group(u,b,-1);self.live[t][3]=False
    def read(self):
        self.visits+=len(self.groups)
        return self.val,[(u,b,n) for (u,b),n in self.groups.items()]
    def move(self,e,done):
        self.P+=e
        while self.heap:
            x,strict,t=self.heap[0]
            if x>self.P or (strict and x==self.P):break
            heappop(self.heap)
            if t not in self.live:continue
            self.changes+=1
            u,base,b,on=self.live[t]
            if on:self.group(u,b,-1)
            q=self.P-base
            if q>=1:
                self.val+=1-min(1,b);del self.live[t]
            else:
                new=width(q+Q(1,t))
                assert new>b
                self.val+=min(1,new)-min(1,b)
                self.live[t][2]=new
                if on:self.group(u,new,1)
                self.schedule(t)
        for t in done:self.live.pop(t,None)

def deriv(x,K):
    u=1+K*x
    j=u.numerator.bit_length()-u.denominator.bit_length()
    if u<1<<j:j-=1
    return j+u/(1<<j)-1

def project(b,K,M):
    """Invert the derivative of the separable regularizer by a knot sweep.
    Stop at total mass one. Round only inside the positive support."""
    knots=sorted(((v-j,1 if j==0 else 1<<(j-1)) for v in b
                  for j in range((K+1).bit_length())),reverse=True)
    last=knots[0][0];mass=Q();rate=0
    for x,change in knots:
        if mass+rate*(last-x)>=K:break
        mass+=rate*(last-x);last=x;rate+=change
    lam=last-(K-mass)/rate
    ideal=[]
    for v in b:
        a=max(Q(),v-lam);j=a.numerator//a.denominator
        ideal.append(((1<<j)*(1+a-j)-1)/K)
    assert sum(ideal)==1
    nums=[int(z*M) for z in ideal]
    for j in sorted(range(K),key=lambda i: nums[i]-ideal[i]*M)[:M-sum(nums)]:
        assert ideal[j]>0
        nums[j]+=1
    return [Q(z,M) for z in nums]

class Tree:
    """Dyadic replay. An interval maps c to min(c+u,v)."""
    def __init__(self,K,h):
        self.K=K;self.h=h;self.levels=[];self.n=0
    def combine(self,x,y):
        u,v=x;r,s=y
        return tuple(i+j for i,j in zip(u,r)),tuple(min(i+j,b) for i,j,b in zip(v,r,s))
    def change(self,i,row):
        assert 0<=i<=self.n
        self.n+=int(i==self.n);d=0;j=i
        val=(tuple(1-x for x in row),(self.h,)*self.K)
        while True:
            if d==len(self.levels):self.levels.append([])
            level=self.levels[d]
            if j==len(level):level.append(val)
            else:level[j]=val
            left=j&~1
            if left+1>=len(level):break
            val=self.combine(level[left],level[left+1]);j//=2;d+=1
        c=(Q(),)*self.K;pos=0
        for l in reversed(range(self.n.bit_length())):
            if (self.n>>l)&1:
                u,v=self.levels[l][pos>>l]
                c=tuple(min(x+y,z) for x,y,z in zip(c,u,v));pos+=1<<l
        return c

class Rational:
    def __init__(self,K,h,m,fast=True,trace=False):
        self.K=K;self.k=K.bit_length()-1;self.m=Q(m);self.h=Q(h)
        assert K>=2 and h>0 and 2<=m<=3
        self.fast=fast;self.ep=(Queue if fast else Scan)();self.cp=(Queue if fast else Scan)()
        self.tree=Tree(K,self.h);self.X=[];self.open={};self.depart=[]
        self.C=self.R=(Q(),)*K;self.w=None;self.t=self.steps=self.peak=self.grad_terms=0
        self.Y=self.J=self.p=self.W=self.cash=self.dual=Q()
        self.trace=[] if trace else None
        self.max_bits=0
    def solve(self,s):
        K=self.K;k=self.k;e=self.m-2;b=min(self.h,s);u=ceilroot(k);B=b*u
        W,op=self.ep.read();theta=ceilroot(Q(s,k))+W/k+e*b/u
        M=1<<(256*K*K*(s+1)**2).bit_length()
        w=list(self.w) if self.w is not None else [Q(M//K+int(j<M%K),M) for j in range(K)]
        tol=Q(1,ceilroot(s))
        def partial(j,x):
            self.grad_terms+=len(op)
            return self.R[j]-theta*deriv(x,K)+6*sum((n*slope(x-v[j],a*(v[j]+Q(1,K))) for v,a,n in op),Q())
        fn=lru_cache(maxsize=2*K)(partial) if self.fast else partial
        while True:
            price=max(Q(),min(Q(1),1+(self.Y-self.J+dot(w,self.C))/B))
            g=[fn(j,x)+e*price*self.C[j] for j,x in enumerate(w)]
            j=max(range(K),key=g.__getitem__);gap=g[j]-dot(w,g)
            if gap<=tol:break
            bvec=[deriv(x,K)+z/theta for x,z in zip(w,g)]
            nw=project(bvec,K,M)
            assert nw!=w
            w=nw;self.steps+=1
        assert sum(w)==1 and min(w)>=0
        if self.trace is not None:self.trace.append((s,tuple(w),W,theta,tuple(g),gap,self.C,self.Y,self.J))
        return tuple(w)
    def event(self,i,z=None):
        self.t+=1;s=self.t;w=self.solve(s)
        if self.w is not None:
            a=sum(((x-y)**2/(x+y+Q(2,self.K)) for x,y in zip(self.w,w)),Q())
            self.ep.move(upper(a,s-1),self.depart);self.depart=[]
        self.w=w
        if z is None:
            row=self.X[i];self.ep.add(s,w)
        else:
            start=self.open[i][0];self.ep.exclude(start);self.depart=[start]
            gains=tuple(gain(x,z) for x in self.X[i])
            self.R=tuple(r+g for r,g in zip(self.R,gains))
            row=tuple(max(Q(),-g) for g in gains)
        C=self.tree.change(i,row)
        assert min(C)>=0
        self.Y+=dot(w,[x-y for x,y in zip(self.C,C)])
        self.J=max(self.J,self.Y);self.C=C
    def update(self,x,releases):
        x=tuple(map(Q,x));s=len(self.X)+1
        assert len(x)==self.K and 0<=min(x)<=max(x)<=self.m
        done=[]
        for i,z in sorted(releases):
            assert i in self.open
            self.event(i,Q(z));_,a,played=self.open.pop(i)
            f=max(Q(),-gain(a,Q(z)));self.cash+=f-a
            if played:self.dual+=f-1
            self.cp.exclude(i+1);done.append(i+1)
        self.X.append(x);self.event(s-1)
        self.peak=max(self.peak,len(self.open)+1)
        W,op=self.cp.read();theta=ceilroot(s)+W
        self.dual=min(self.dual,theta+self.m*self.peak+2)
        def grad(p):return self.dual-theta*p+self.m*sum((n*slope(p-v,b) for v,b,n in op),Q())
        lo=Q();hi=Q(1)
        if grad(lo)<=0:p=lo
        elif grad(hi)>=0:p=hi
        else:
            while True:
                p=(lo+hi)/2;g=grad(p)
                if abs(g)<=Q(1,ceilroot(s)):break
                if g>0:lo=p
                else:hi=p
        if s>1:self.cp.move(upper((p-self.p)**2,s-1),done)
        self.p=p;self.cp.add(s,p)
        play=s-self.cash>=self.m
        action=max(Q(),dot(self.w,x)-4*p) if play else Q()
        self.cash+=action;self.open[s-1]=(self.t,action,play)
        assert self.cash<=s and 0<=action<=max(x)
        self.max_bits=max(self.max_bits,*(max(v.numerator.bit_length(),v.denominator.bit_length()) for v in (*self.w,p,action,self.cash,self.Y,self.J,*self.C,*self.R)))
        return action
