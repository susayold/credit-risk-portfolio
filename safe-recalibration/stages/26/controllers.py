"""Stage 26. Fractional controllers, indexed full feedback and exact replay
of implemented actions. Float solves are diagnostics of real-arithmetic proofs.
No future schedule, outcomes, censoring flags or test-law labels enter update.
"""
from fractions import Fraction as Q
from math import sqrt,exp,log,hypot,fsum
S=1<<44
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def dist(a,b):return sum(abs(x-y) for x,y in zip(a,b))
def sig(a):
    u=exp(-abs(a))
    return (1 if a>=0 else u)/(1+u)
def soft(x):
    m=max(x);a=[exp(y-m) for y in x];z=fsum(a)
    return [y/z for y in a]
def grid(w):
    counts=[int(S*v) for v in w]
    j=w.index(max(w));counts[j]+=S-sum(counts)
    assert min(counts)>=0
    return [Q(v,S) for v in counts]
def gain(a,z):return min(a,2*max(0,z)-a)
class Cash:
    """Lemma 11. Replayed charges are fractions, the projected dual is numeric."""
    def __init__(self,m):
        self.m=m;self.c=Q(0);self.peak=self.skip=self.W=self.U=0
        self.p=0.;self.live={};self.maxgap=0.
    def play(self,s,v,ev):
        old=list(self.live.values())
        for i,z in ev:
            y,play,p,q=self.live.pop(i)
            f=max(0,-gain(y,z))
            self.c+=f-y
            if play:self.U+=float(f-1)
        m=float(self.m);self.peak=max(self.peak,len(self.live)+1)
        theta=sqrt(s)+self.W
        self.U=min(self.U,theta+m*self.peak+2)
        anchors=[(x[2],sqrt(1/(i+1)+x[3])) for i,x in self.live.items() if x[3]<1]
        def grad(p):
            return self.U-theta*p+m*fsum((p-u)/hypot(p-u,d) for u,d in anchors)
        if grad(0)<=0:p=0.
        elif grad(1)>=0:p=1.
        else:
            l,r=0.,1.
            for _ in range(44):
                p=(l+r)/2;g=grad(p)
                if abs(g)<=.5/sqrt(s):break
                if g>0:l=p
                else:r=p
        gap=max(grad(p)*(1-p),-p*grad(p))
        self.maxgap=max(self.maxgap,gap*sqrt(s));assert gap*sqrt(s)<=1+1e-10
        play=s-self.c>=self.m
        self.skip+=int(not play)
        a=max(Q(0),v-4*Q(round(p*S),S)) if play else Q(0)
        self.c+=a;assert self.c<=s and 0<=a<=v<=self.m
        e=(p-self.p)**2
        for row in old:
            q=row[3];self.W+=min(1,sqrt(q+e))-min(1,sqrt(q));row[3]+=e
        self.live[s-1]=[a,play,p,0.]
        self.p=p
        return a

class Replay:
    def __init__(self,K,h,m):
        self.K=K;self.k=K.bit_length()-1;self.h=Q(h);self.m=Q(m)
        assert h>0 and 2<=m<=3
        self.snap=[[Q(0)]*K];self.rows=[];self.X=[];self.released=set()
        self.cash=Cash(self.m);self.B=float(h)*sqrt(self.k)
        self.Y=self.J=0.;self.w=[1./K]*K;self.proposals=[]
    def change(self,i,row):
        if i==len(self.rows):self.rows.append(row);self.snap.append(None)
        else:self.rows[i]=row
        for j in range(i,len(self.rows)):
            a=[min(self.h,v+1-u) for v,u in zip(self.snap[j],self.rows[j])]
            assert min(a)>=0
            self.snap[j+1]=a
    def update(self,x,releases):
        s=len(self.X)+1
        ev=sorted((i,Q(z)) for i,z in releases)
        for i,z in ev:
            assert 0<=i<s-1 and i not in self.released
            self.released.add(i)
        row=list(map(Q,x));assert len(row)==self.K and 0<=min(row)<=max(row)<=self.m
        self.X.append(row);self.issue(s,row,ev)
        v=dot(grid(self.w),row);self.proposals.append(v)
        return self.cash.play(s,v,ev)

class Entropy(Replay):
    """Horizon-free controller in GD25 section 11.2, real arithmetic variant."""
    def __init__(self,K,h,m):
        super().__init__(K,h,m)
        self.W=self.steps=self.maxgap=0.;self.live={};self.R=[0.]*K
    def issue(self,s,x,ev):
        old=list(self.live.values());K=self.K;h=float(self.h);eps=float(self.m)-2
        for i,z in ev:
            wi,q=self.live.pop(i)
            g=[gain(v,z) for v in self.X[i]]
            self.R=[t+float(y) for t,y in zip(self.R,g)]
            fees=[max(0,-v) for v in g]
            self.Y-=dot(wi,[float(v-f) for v,f in zip(self.X[i],fees)])
            self.change(i,fees)
        C=list(map(float,self.snap[-1]));prev=self.w
        l=2*sig((self.Y-self.J+dot(prev,C))/self.B)
        self.change(s-1,x)
        now=list(map(float,self.snap[-1]))
        theta=sqrt(s/self.k)+self.W/self.k+3*eps*h/sqrt(self.k)
        score=[r+eps*l*c for r,c in zip(self.R,now)]
        anchors=[(wi,sqrt(1/(i+1)+q)) for i,(wi,q) in self.live.items() if q<1]
        def partial(j,z):
            g=score[j]-theta*log(z+1/K)
            for u,b in anchors:
                d=z-u[j];a=b*(u[j]+1/K)
                g+=(12 if d>0 else -12)*(1-(a/(abs(d)+a))**2)
            return g
        # Pairwise simplex ascent. The convex distance terms only help ascent.
        w=prev[:];g=[partial(i,v) for i,v in enumerate(w)]
        for it in range(100000):
            j=max(range(K),key=g.__getitem__);gap=g[j]-dot(w,g)
            if gap*sqrt(s)<=.8:break
            i=min((i for i in range(K) if w[i]>0),key=g.__getitem__)
            amount=min(w[i],(g[j]-g[i])/(2*K*theta))
            assert amount>0
            w[j]+=amount;w[i]-=amount
            for a in (i,j):g[a]=partial(a,w[a])
        else:raise ArithmeticError("simplex did not certify")
        self.steps+=it;self.maxgap=max(self.maxgap,gap*sqrt(s))
        assert abs(sum(w)-1)<1e-10 and min(w)>=0 and gap*sqrt(s)<=1
        self.Y+=dot(w,[a-b for a,b in zip(C,now)]);self.J=max(self.J,self.Y)
        e=sum((a-b)**2/(a+b+2/K) for a,b in zip(prev,w))
        for item in old:
            q=item[1];self.W+=min(1,sqrt(q+e))-min(1,sqrt(q));item[1]+=e
        self.w=w;self.live[s-1]=[w,0.]

class Event(Replay):
    """Algorithm 3. Two choices of encoded costs. Both use the same cash repair."""
    def __init__(self,K,h,m,T,one=True,trace=False):
        super().__init__(K,h,m)
        self.E=2*T;self.one=one;self.trace=[] if trace else None
        self.scale=32 if one else 6
        self.rx=max(sqrt(T),float(h))/sqrt(self.k) if one else sqrt((9*self.E+h*h/4*log(self.E+1))/log(K))
        self.rv=float(h*h)/(16*self.rx if one else 4*self.rx)
        self.t=0;self.acc=[0.]*K;self.Z=0.;self.A=[0.]*K;self.states=[]
        self.prev=None;self.pos={};self.maxerr=self.maxchange=self.maxcost=self.drift=self.driftbound=0.
        self.reg=[0.]*K;self.iterations=0;self.square=0.
    def solve(self):
        # Conditional KL optimizers of equation (8). Slack has logit zero.
        w=[1/self.K]*self.K
        for it in range(80):
            if self.one:
                v=sig((self.Z+dot(w,self.A))/(16*self.rv))
                new=soft([(r+v*a/16)/self.rx for r,a in zip(self.acc,self.A)])
            else:
                states=self.states+[(list(map(float,self.snap[-1])),self.Y)]
                logits=[(y+dot(w,c))/(4*self.rv) for c,y in states]
                logits[-1]+=log(self.E-self.t)
                v=soft([0.]+logits)[1:]
                new=soft([(self.acc[j]+sum(p*c[j] for p,(c,y) in zip(v,states))/4)/self.rx for j in range(self.K)])
            err=dist(new,w)
            if err<1e-13:break
            w=new
        assert err<1e-12
        self.iterations+=it+1;self.maxerr=max(self.maxerr,err)
        return new
    def event(self,i,z=None):
        assert self.t<self.E
        w=self.solve()
        if self.prev is not None:
            d=dist(w,self.prev);self.maxchange=max(self.maxchange,d)
            assert d*self.rx<=12+1e-7
            self.square+=d*d
        self.prev=w;before=list(map(float,self.snap[-1]))
        price=2*sig((self.Y-self.J+dot(w,before))/self.B)
        if z is None:
            self.pos[i]=(self.t,w);row=self.X[i];reward=[0.]*self.K
        else:
            t,wi=self.pos.pop(i);self.drift+=dist(wi,w);self.driftbound+=min(2,12*(self.t-t)/self.rx)
            g=[gain(v,z) for v in self.X[i]];row=[max(0,-x) for x in g]
            reward=[float(x+3)/self.scale for x in g]
        self.change(i,row)
        C=list(map(float,self.snap[-1]));delta=[a-b for a,b in zip(before,C)]
        self.Y+=dot(w,delta);self.J=max(self.J,self.Y)
        if self.one:
            A=[price*c for c in C];inc=[a-b for a,b in zip(self.A,A)]
            self.maxcost=max(self.maxcost,max(map(abs,inc)))
            assert self.maxcost<=13.5+1e-7
            self.Z+=dot(w,inc);self.A=A
        else:
            inc=delta;self.states.append((C,self.Y))
        self.acc=[r+v for r,v in zip(self.acc,reward)]
        self.reg=[r+v-dot(w,reward) for r,v in zip(self.reg,reward)]
        self.t+=1
        if self.trace is not None:self.trace.append((i,z,w,C,inc,reward,price))
        return w
    def issue(self,s,x,ev):
        for i,z in ev:self.event(i,z)
        self.w=self.event(s-1)
    def complete_for_audit(self,Z):
        assert 2*len(self.X)==self.E
        # Only after all original actions have been frozen.
        for i in sorted(self.pos):self.event(i,Q(Z[i]))
        assert self.t==self.E and self.drift<=self.driftbound+1e-7
        if self.one:
            rhs=self.Z+2*float(self.h)+2*self.B*log(2)+float(self.h)**2*self.square/(4*self.B)
            assert self.J<=rhs+1e-7
            penalty=(self.Z+0.)*float(self.m-2)/32
        else:penalty=self.J/4
        limit=self.rx*log(self.K)+self.rv*log(2 if self.one else self.E+1)+9*self.E/self.rx
        assert max(self.reg)+penalty<=limit+1e-7
        return limit
