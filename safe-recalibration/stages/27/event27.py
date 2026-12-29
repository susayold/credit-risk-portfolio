"""Stage 27 one-resource controllers. Only the legacy comparison needs T.
update takes a row of advice and the indexed releases available before issue.
Always use exact Fraction rows for the ledger. All entropy solves are numerical.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'26'))
from controllers import Replay,Event,Entropy,dist,dot,sig,gain,Q
from math import sqrt,log,ceil

class Stream(Replay):
    def __init__(self,K,h,m,trace=False):
        super().__init__(K,h,m)
        self.t=0;self.live={};self.drift=self.gap=0.
        self.trace=[] if trace else None
        self.restarts=0
    def issue(self,s,x,ev):
        for i,z in ev:self.event(i,z)
        self.event(s-1,None)
    def complete(self,zs):
        assert len(zs)==len(self.X)
        for i in sorted(self.live):self.event(i,Q(zs[i]))
        assert not self.live and self.t==2*len(zs)
    def event(self,i,z):
        # Solve without passing the type, identity, or outcome of this event.
        w=self.solve()
        before=list(map(float,self.snap[-1]))
        if z is None:
            row=self.X[i];reward=[0.]*self.K
            self.live[i]=[w,0.,self.t+1]
        else:
            self.departed=self.live.pop(i)
            wi,q,start=self.departed
            self.drift+=dist(w,wi)
            g=[gain(x,z) for x in self.X[i]]
            row=[max(0,-v) for v in g];reward=list(map(float,g))
        self.incorporate(i,row,z)
        C=list(map(float,self.snap[-1]));d=[a-b for a,b in zip(before,C)]
        assert max(map(abs,d))<=3+1e-9
        y,j=self.Y,self.J
        self.Y+=dot(w,d);self.J=max(self.J,self.Y)
        self.feedback(w,before,C,reward,y,j)
        if self.trace is not None:self.trace.append((i,z,w,before,C,reward,y,j,self.Y,self.J,self.restarts))
        self.t+=1;self.w=w
    def incorporate(self,i,row,z):self.change(i,row)

class Epoch(Stream):
    """Geometric fixed-scale calls. Restart only the virtual problem."""
    def __init__(self,K,h,m,trace=False):
        super().__init__(K,h,m,trace)
        self.size=max(1,ceil(self.h**2));self.n=0;self.offset=0
        self.jtotal=0.
        self.reset()
    def reset(self):
        self.rx=sqrt(self.size/self.k);self.rv=float(self.h**2)/(16*self.rx)
        self.Y=self.J=self.Z=0.
        self.A0=2*float(self.h)*sig(float(self.h)/self.B)
        self.A=[self.A0]*self.K;self.acc=[0.]*self.K
        self.snap=[[self.h]*self.K];self.rows=[]
    def solve(self):
        if self.n==self.size:
            self.jtotal+=self.J;self.n=0;self.size*=2;self.restarts+=1
            self.offset+=len(self.rows)
            self.reset()
        # Cost discrepancy is (A0-A)/32. The common offset cancels in softmax.
        self.one=True;self.maxerr=self.gap;self.iterations=0
        self.Z-=self.A0
        w=Event.solve(self)
        self.Z+=self.A0;self.gap=self.maxerr
        return w
    def incorporate(self,i,row,z):
        if i>=self.offset:self.change(i-self.offset,row)
        else:assert z is not None
    def feedback(self,w,before,C,reward,y,j):
        price=2*sig((y-j+dot(w,before))/self.B)
        A=[price*x for x in C];inc=[a-b for a,b in zip(self.A,A)]
        assert max(map(abs,inc))<13.500001
        self.Z+=dot(w,inc);self.A=A
        self.acc=[r+g/32 for r,g in zip(self.acc,reward)]
        self.n+=1

class Anchored(Stream):
    """One resource d/8 above baseline. Expert updates use binary entropy
    with record subtraction, interval corrections and a growing learning scale.
    """
    def __init__(self,K,h,m,trace=False):
        super().__init__(K,h,m,trace)
        self.R=[0.]*K;self.W=0.;self.iters=0;self.departed=None
    def solve(self):
        s=self.t+1;K=self.K;eps=float(self.m)-2
        theta=sqrt(s/self.k)+self.W/self.k+eps*float(self.h)/sqrt(self.k)
        C=list(map(float,self.snap[-1]))
        prev=self.w;w=prev[:]
        active=list(self.live.values())
        anchors=[(u,sqrt(1/a+q)) for u,q,a in active if q<1]
        def grad():
            price=2*eps*sig((self.Y-self.J+dot(w,C))/self.B)
            g=[r+price*c-theta*log(x+1/K) for r,c,x in zip(self.R,C,w)]
            for u,width in anchors:
                for j in range(K):
                    a=width*(u[j]+1/K);d=w[j]-u[j]
                    g[j]+=(6 if d>0 else -6)*(1-(a/(abs(d)+a))**2)
            return g
        for step in range(100000):
            g=grad();j=max(range(K),key=g.__getitem__)
            gap=(g[j]-dot(w,g))*sqrt(s)
            if gap<=.8:break
            amount=min(1.,(g[j]-dot(w,g))/(2*K*theta))
            assert amount>0
            i=min((l for l in range(K) if w[l]>0),key=g.__getitem__)
            move=min(w[i],(g[j]-g[i])/(2*K*theta))
            if move*(g[j]-g[i]-K*theta*move)>=amount*(g[j]-dot(w,g)-K*theta*amount):
                w[j]+=move;w[i]-=move
            else:
                w=[x*(1-amount) for x in w];w[j]+=amount
        else:raise ArithmeticError('no numerical certificate')
        assert abs(sum(w)-1)<1e-9 and min(w)>=0
        self.gap=max(self.gap,gap);self.iters+=step
        energy=sum((x-z)**2/(x+z+2/K) for x,z in zip(prev,w))
        # Only after the solve do we charge the transition into s.
        if self.departed is not None:
            active.append(self.departed);self.departed=None
        for item in active:
            q=item[1];item[1]+=energy
            self.W+=min(1,sqrt(item[1]))-min(1,sqrt(q))
        return w
    def feedback(self,w,before,C,reward,y,j):
        self.R=[r+g for r,g in zip(self.R,reward)]
