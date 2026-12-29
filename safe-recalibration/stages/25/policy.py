"""Stage 25 adaptive grid. Derived from Stage 24. Exact rational arithmetic. Uses the stage 19 mesh,
simplex exchange and restart logic. Both constrained branches now use a
release-by-release record. Input issue identifiers are zero based."""
from fractions import Fraction as Q
from math import isqrt

def dot(u,v):return sum((x*y for x,y in zip(u,v)),Q(0))
def gain(x,z):return min(x,2*max(0,z)-x)
def up(x,M=1):
    """Upper dyadic square root."""
    x=Q(x)
    a=x.numerator*M*M
    b=x.denominator
    v=isqrt(a//b)
    return Q(v+int(v*v*b<a),M)

def exchange(w,R,theta,scale,openings,M,s):
    """Grid coordinates as integers. Recompute exactly two partials after each transfer."""
    K=len(w)
    Z=[int(x*M) for x in w]
    U,V=theta.as_integer_ratio()
    tol=isqrt(s-1)+1
    C=K*M
    g=[None]*K
    const=[]
    for j in range(K):
        row=[]
        for u,a in openings:
            y=int(u[j]*M)
            row.append((y,int(a*M)*(K*y+M)))
        const.append(row)
    def refresh(j):
        z=Z[j]
        h=M+K*z
        r=h.bit_length()-M.bit_length()
        b=M<<r
        f=R[j]
        num=f.numerator*V*b-U*((r-1)*b+h)*f.denominator
        den=f.denominator*V*b
        for y,B in const[j]:
            if z==y:continue
            A=abs(z-y)*C
            d=(A+B)**2
            num=num*d+(scale if z>y else -scale)*den*A*(A+2*B)
            den*=d
        g[j]=(num,den)
    for j in range(K):refresh(j)
    steps=0
    while True:
        i=None;j=0;sum_n=0;sum_d=1
        for l,(a,b) in enumerate(g):
            if a*g[j][1]>b*g[j][0]:j=l
            if Z[l]:
                if i is None or a*g[i][1]<b*g[i][0]:i=l
                sum_n=sum_n*b+Z[l]*a*sum_d
                sum_d*=b
        A,B=g[j];c,d=g[i]
        if (M*A*sum_d-sum_n*B)*tol<=M*B*sum_d:
            return tuple(Q(z,M) for z in Z),steps
        move=min(Z[i],M*(A*d-B*c)*V//(4*K*U*B*d))
        assert move>0
        Z[i]-=move;Z[j]+=move;steps+=1
        refresh(i);refresh(j)

def smooth(d,a):
    v=1-(a/(abs(d)+a))**2
    return v if d>=0 else -v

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

class BitPolicy:
    """Fixed phase length N. Inputs should be int, Fraction or exact decimal strings."""
    def __init__(self,K,h,e,N):
        self.N=N;self.k=k=K.bit_length()-1;self.K=K
        self.S=1<<isqrt(256*N-1).bit_length()
        self.P=1<<N.bit_length()
        self.carry=self.fine=self.clamps=0
        self.rounding="adaptive"
        self.e=e=Q(e);self.m=2+e;self.h=h=Q(h)
        assert K>=2 and N>=1 and h>=0 and 0<=e<=1
        self.kind='large' if e==0 or h>=e*N else ('small' if h*k<=e*N else 'middle')
        self.B=h*up(k) if self.kind=='small' else 12*max(1,up(e*h*N))
        self.M=M=1<<(512*K*(N+1)**3).bit_length()
        self.w=tuple(Q(M//K+int(i<M%K),M) for i in range(K))
        self.p=self.dual=self.cash=self.Y=self.J=Q(0)
        self.live={};self.R=[Q(0)]*K;self.peak=0;self.steps=0
        self.C=(h,)*K;self.charges=[];self.snap=[self.C]
        self.n=0;self.W=self.Wd=Q(0)
    def update(self,x,releases):
        self.n+=1;s=self.n
        K,h,m,k,e,M=self.K,self.h,self.m,self.k,self.e,self.M
        large=self.kind=='large'
        x=tuple(map(Q,x))
        assert len(x)==K and 0<=min(x)<=max(x)<=m and s<=self.N
        S=self.S
        x=tuple(Q((v.numerator*S)//v.denominator,S) for v in x)
        dirty=len(self.charges)
        old=list(self.live.values());dual=self.dual
        for i,z in sorted(releases):
            tau=min(6,max(0,2*Q(z)))
            lo=(S*tau.numerator)//tau.denominator if tau else 0
            hi=-((-S*tau.numerator)//tau.denominator) if tau else 0
            z=Q(hi,2*S)
            u,p,a,X,played,_,_=self.live.pop(i)
            f=max(0,a-Q(lo,S))
            self.cash+=f-a
            if played:dual+=f-1
            if played or not large:
                self.R=[r+gain(v,z)/(m if large else 1) for r,v in zip(self.R,X)]
            if not large:
                F=tuple(max(0,-gain(v,z)) for v in X)
                self.charges[i]=F;dirty=min(dirty,i)
                self.Y+=dot(u,F)-dot(u,X)
        self.peak=max(self.peak,len(self.live)+1)
        op=[];od=[]
        for i,(u,p,_,__,___,q,t) in self.live.items():
            if q<1:op.append((u,up(Q(1,i+1)+q,M)))
            if t<1:od.append((p,up(Q(1,i+1)+t,M)))
        p,self.dual=prefix(not large,up(s,M)+self.Wd,m,self.peak,dual,od,s)
        play=(s-self.cash>=m)
        alpha=Q(0);slope=Q(0)
        lprev=self.w
        theta=up(Q(s if large else self.N,k),M)+self.W/k
        if not large:
            prior=self.snap[dirty]
            for r in range(dirty,len(self.charges)):
                prior=tuple(min(h,b+1-a) for b,a in zip(prior,self.charges[r]))
                self.snap[r+1]=prior
            self.charges.append(x)
            self.C=tuple(min(h,b+1-a) for b,a in zip(prior,x))
            assert min(self.C)>=0
            self.snap.append(self.C)
            if self.kind=='small':
                slope=min(Q(1),max(Q(0),1+(self.Y-self.J+dot(lprev,prior))/self.B)) if h else Q(0)
                theta+=6*e*h/up(k)
            else:
                inv=self.B/(self.B+self.J-self.Y)
                slope=inv**2
        vec=[r+e*slope*b for r,b in zip(self.R,self.C)]
        w,n=exchange(self.w,vec,theta,1 if large else 12,op,M,s)
        self.steps+=n
        u=dot(w,x)
        if self.kind=='middle':
            alpha=2*inv**3*dot(w,prior)/self.B
            self.Y+=u-1;self.J=max(self.J,self.Y)
        elif self.kind=='small':
            self.Y+=dot(w,prior)-dot(w,self.C)
            self.J=max(self.J,self.Y)
        self.info=(slope,alpha,u)
        v=(1-e*alpha/2)*u
        a=(2*u/(2+m*p) if large else max(Q(0),v-4*p)) if play else Q(0)
        # Work in units of 1/(2*S*P). Never accumulate raw rational errors.
        self.ideal=a
        P=self.P
        if self.rounding=="adaptive":
            target=round(a*(2*S*P))+self.carry
            j=(target+P)//(2*P)
            b=2*j if 3*abs(target-2*j*P)<=2*P else 2*j+(1 if target>2*j*P else -1)
            prev=b
            b=max(0,min(int(2*S*max(x)),b))
            self.clamps+=int(prev!=b)
            self.carry=target-b*P
            assert 3*abs(self.carry)<=2*P
            self.fine+=b%2
            a=Q(b,2*S)
        elif self.rounding in ("nearest","fine"):
            D=S if self.rounding=="nearest" else 2*S
            a=Q(round(D*a),D)
        else:raise ValueError(self.rounding)
        self.cash+=a
        assert 0<=a<=max(x) and self.cash<=s
        if s>1:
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
    """Exact shared denominator version of the GD18 certificate and endpoint test."""
    from itertools import accumulate
    t=len(ends)
    if t<=k:return Q(t),0
    M=1<<(512*k*t*t).bit_length()
    def root(a,b):
        n=M*M*a;r=isqrt(n//b)
        return r+(r*r*b<n)
    def fg(P,D,value):
        c=[0]+list(accumulate(P))
        diff=[0]*(t+1);f=0
        B=16*D
        for i,end in enumerate(ends):
            A=16*k*(c[end]-c[i])+D//t
            if value:f+=root(A,A+B)
            v=k*root(B**4,A*(A+B)**3)
            diff[i]+=v;diff[end]-=v
        return f,list(accumulate(diff[:-1]))
    P=[1]*t;D=t;it=0
    while True:
        f,g=fg(P,D,True)
        j=max(range(t),key=g.__getitem__)
        gap=D*g[j]-sum(a*b for a,b in zip(P,g))
        if 2*gap<=(isqrt(t-1)+1)*M*D:
            return min(Q(t),Q(3,2)*(Q(f,M)+Q(gap,2*M*D)+Q(1,64))),it
        H=1
        while True:
            Y=[(H-1)*v for v in P];Y[j]+=D
            _,a=fg(Y,H*D,False)
            if 2*(a[j]*D-sum(x*y for x,y in zip(P,a)))>=gap:break
            H*=2
        P=Y;D*=H;it+=1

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
